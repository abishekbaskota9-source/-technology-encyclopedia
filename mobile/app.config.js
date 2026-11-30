// EAS project ID is supplied through the EXPO_PROJECT_ID environment variable
// in the release workflow; no private credentials are stored in source control.
module.exports = ({ config }) => ({
  ...config,
  extra: {
    ...(config.extra || {}),
    eas: {
      ...((config.extra && config.extra.eas) || {}),
      ...(process.env.EXPO_PROJECT_ID ? { projectId: process.env.EXPO_PROJECT_ID } : {})
    }
  }
});
