# Put the FORGEJO__section__KEY variables in app.ini: change the keys that are there, add the others. Everything else stays.
function clean(s) { s = gensub(/_0[xX]2[eE]_/, ".", "g", s); return gensub(/_0[xX]2[dD]_/, "-", "g", s) }
function rest(sec,   k, p) { for (k in val) { split(k, p, SUBSEP); if (p[1] == sec && !(k in done)) { print p[2] " = " val[k]; done[k] = 1 } } }
BEGIN {
  for (e in ENVIRON) if (match(e, /^FORGEJO__(.*)__([A-Za-z0-9_]+)$/, m)) {
    v = ENVIRON[e]; name = substr(e, 10)
    if (name ~ /__FILE$/) { f = v; v = ""; while ((getline line < f) > 0) v = v (v == "" ? "" : "\n") line; close(f); name = substr(name, 1, length(name) - 6) }
    i = 0; while ((j = index(substr(name, i + 1), "__")) > 0) i += j + 1      # the last "__" splits section and key
    val[clean(i ? substr(name, 1, i - 2) : ""), clean(substr(name, i + 1))] = v
  }
  sec = ""
}
/^[ \t]*\[/ { rest(sec); sec = gensub(/^[ \t]*\[([^]]*)\].*/, "\\1", 1); seen[sec] = 1; print; next }
match($0, /^[ \t]*([A-Za-z0-9_.-]+)[ \t]*=/, m) && ((sec, m[1]) in val) { if (!((sec, m[1]) in done)) print m[1] " = " val[sec, m[1]]; done[sec, m[1]] = 1; next }
{ print }
END { rest(sec); for (k in val) { split(k, p, SUBSEP); if (!(k in done)) { print "\n[" p[1] "]"; rest(p[1]) } } }
