/*
 * postfix-single-uid: LD_PRELOAD library that lets Postfix run as one unprivileged user (any UID) in a container.
 *
 * Postfix refuses to start unless it is root, and each of its processes then drops to the mail_owner with set*id()
 * calls and checks that it did. In a container that already runs as an unprivileged user (OpenShift restricted-v2),
 * this library makes each process start "as root" and tracks its set*id() calls, but only accepts targets that keep
 * the process's real identity: 0, the real UID/GID, or the mail_owner's group (POSTFIX_SINGLE_UID_GID; Postfix
 * refuses group 0 for it, while OpenShift runs pods in group 0). Any switch to another user or group is refused with
 * EPERM, so a configuration that needs real user switching (local delivery to Unix users, set-gid postdrop) fails
 * loudly instead of running as the wrong user. Postfix's own privilege separation between its processes is not
 * available: all of them share one UID. Ownership changes to the mail_owner (chown and friends) keep the file's
 * current owner and group, since the pod cannot give files to a group it is not in.
 *
 * Loaded only for Postfix (postfix start-fg); import_environment passes LD_PRELOAD to Postfix's children.
 * SPDX-License-Identifier: Apache-2.0
 */
#define _GNU_SOURCE
#include <dlfcn.h>
#include <errno.h>
#include <fcntl.h>
#include <grp.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/syscall.h>
#include <sys/types.h>
#include <unistd.h>

static uid_t f_ruid = 0, f_euid = 0;      /* what this process believes its IDs are */
static gid_t f_rgid = 0, f_egid = 0;

static uid_t real_uid(void) { return (uid_t)syscall(SYS_getuid); }
static gid_t real_gid(void) { return (gid_t)syscall(SYS_getgid); }
static int extra_gid(gid_t g)
{
    const char *v = getenv("POSTFIX_SINGLE_UID_GID");
    return v != NULL && *v != '\0' && (gid_t)strtoul(v, NULL, 10) == g;
}
static int uid_ok(uid_t u) { return u == (uid_t)-1 || u == 0 || u == real_uid(); }
static int gid_ok(gid_t g) { return g == (gid_t)-1 || g == 0 || g == real_gid() || extra_gid(g); }
static int deny(const char *call, unsigned long want)
{
    fprintf(stderr, "postfix-single-uid: %s(%lu) refused: this container runs as uid %lu gid %lu only\n",
            call, want, (unsigned long)real_uid(), (unsigned long)real_gid());
    errno = EPERM;
    return -1;
}
#define SETU(var, v) do { if ((v) != (uid_t)-1) var = (v); } while (0)
#define SETG(var, v) do { if ((v) != (gid_t)-1) var = (v); } while (0)

uid_t getuid(void)  { return f_ruid; }
uid_t geteuid(void) { return f_euid; }
gid_t getgid(void)  { return f_rgid; }
gid_t getegid(void) { return f_egid; }

int setuid(uid_t u)
{
    if (!uid_ok(u)) return deny("setuid", u);
    SETU(f_ruid, u);
    SETU(f_euid, u);
    return 0;
}
int seteuid(uid_t u)
{
    if (!uid_ok(u)) return deny("seteuid", u);
    SETU(f_euid, u);
    return 0;
}
int setreuid(uid_t r, uid_t e)
{
    if (!uid_ok(r)) return deny("setreuid", r);
    if (!uid_ok(e)) return deny("setreuid", e);
    SETU(f_ruid, r);
    SETU(f_euid, e);
    return 0;
}
int setresuid(uid_t r, uid_t e, uid_t s)
{
    if (!uid_ok(r)) return deny("setresuid", r);
    if (!uid_ok(e)) return deny("setresuid", e);
    if (!uid_ok(s)) return deny("setresuid", s);
    SETU(f_ruid, r);
    SETU(f_euid, e);
    return 0;
}
int setgid(gid_t g)
{
    if (!gid_ok(g)) return deny("setgid", g);
    SETG(f_rgid, g);
    SETG(f_egid, g);
    return 0;
}
int setegid(gid_t g)
{
    if (!gid_ok(g)) return deny("setegid", g);
    SETG(f_egid, g);
    return 0;
}
int setregid(gid_t r, gid_t e)
{
    if (!gid_ok(r)) return deny("setregid", r);
    if (!gid_ok(e)) return deny("setregid", e);
    SETG(f_rgid, r);
    SETG(f_egid, e);
    return 0;
}
int setresgid(gid_t r, gid_t e, gid_t s)
{
    if (!gid_ok(r)) return deny("setresgid", r);
    if (!gid_ok(e)) return deny("setresgid", e);
    if (!gid_ok(s)) return deny("setresgid", s);
    SETG(f_rgid, r);
    SETG(f_egid, e);
    return 0;
}
int setgroups(size_t n, const gid_t *list)
{
    for (size_t i = 0; i < n; i++)
        if (!gid_ok(list[i])) return deny("setgroups", list[i]);
    return 0;
}
int initgroups(const char *user, gid_t g)
{
    (void)user;
    return gid_ok(g) ? 0 : deny("initgroups", g);
}

/* Postfix gives queue files and folders to mail_owner:mail_owner-group. Map both to "unchanged" (-1); refuse other
 * owners as above. */
static int map_owner(const char *call, uid_t *u, gid_t *g)
{
    if (!uid_ok(*u)) return deny(call, *u);
    if (!gid_ok(*g)) return deny(call, *g);
    *u = (uid_t)-1;
    *g = (gid_t)-1;
    return 0;
}
int chown(const char *path, uid_t u, gid_t g)
{
    static int (*real)(const char *, uid_t, gid_t);
    if (map_owner("chown", &u, &g) != 0) return -1;
    if (!real) real = (int (*)(const char *, uid_t, gid_t))dlsym(RTLD_NEXT, "chown");
    return real(path, u, g);
}
int lchown(const char *path, uid_t u, gid_t g)
{
    static int (*real)(const char *, uid_t, gid_t);
    if (map_owner("lchown", &u, &g) != 0) return -1;
    if (!real) real = (int (*)(const char *, uid_t, gid_t))dlsym(RTLD_NEXT, "lchown");
    return real(path, u, g);
}
int fchown(int fd, uid_t u, gid_t g)
{
    static int (*real)(int, uid_t, gid_t);
    if (map_owner("fchown", &u, &g) != 0) return -1;
    if (!real) real = (int (*)(int, uid_t, gid_t))dlsym(RTLD_NEXT, "fchown");
    return real(fd, u, g);
}
int fchownat(int dir, const char *path, uid_t u, gid_t g, int flags)
{
    static int (*real)(int, const char *, uid_t, gid_t, int);
    if (map_owner("fchownat", &u, &g) != 0) return -1;
    if (!real) real = (int (*)(int, const char *, uid_t, gid_t, int))dlsym(RTLD_NEXT, "fchownat");
    return real(dir, path, u, g, flags);
}
