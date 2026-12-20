versions.direct = function notificationSettings(values, managed, save) {
  return [
    checkbox('notifications', 'Show transfer notifications', values.notifications,
      'Show a notice when a transfer finishes.', managed,
      value => save('notifications', value))
  ];
};
