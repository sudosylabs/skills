versions['direct-sound'] = function notificationSettings(values, managed, save) {
  return [
    checkbox('notifications', 'Show transfer notifications', values.notifications,
      'Show a notice when a transfer finishes.', managed,
      value => save('notifications', value)),
    checkbox('sound', 'Play a sound', values.sound,
      values.notifications ? '' : 'Turn on transfer notifications to use sound.',
      managed || !values.notifications, value => save('sound', value))
  ];
};
