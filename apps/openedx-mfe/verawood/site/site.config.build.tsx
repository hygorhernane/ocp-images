// SPDX-License-Identifier: AGPL-3.0-only
// The site around the instructor dashboard and the notifications. Names and addresses here are only placeholders:
// at start the page reads the real ones from its own host (runtimeConfigJsonUrl), which nginx passes on to the LMS.
import {
  EnvironmentTypes, footerApp, headerApp, shellApp, type SiteConfig,
} from '@openedx/frontend-base';
import { instructorDashboardApp } from '@openedx/frontend-app-instructor-dashboard';
import { notificationsApp } from '@openedx/frontend-app-notifications';

import '@openedx/frontend-base/shell/style';
import '@edx/brand/core.min.css';
import '@edx/brand/light.min.css';

const placeholder = 'https://not-configured.invalid';

const config: SiteConfig = {
  siteId: 'openedx',
  siteName: 'Open edX',
  environment: EnvironmentTypes.PRODUCTION,
  baseUrl: placeholder,
  lmsBaseUrl: placeholder,
  cmsBaseUrl: placeholder,
  loginUrl: `${placeholder}/login`,
  logoutUrl: `${placeholder}/logout`,
  accessTokenCookieName: 'edx-jwt-cookie-header-payload',
  runtimeConfigJsonUrl: '/api/frontend_site_config/v1/',
  apps: [shellApp, headerApp, footerApp, instructorDashboardApp, notificationsApp],
};

export default config;
