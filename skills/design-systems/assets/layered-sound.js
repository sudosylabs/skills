versions['layered-sound'] = function notificationSettings(values, managed, save) {
  const layout = [{ key: 'notifications', kind: 'toggle' },
    { key: 'sound', kind: 'toggle' }];
  const labels = { notifications: 'Show transfer notifications', sound: 'Play a sound' };
  const hints = { notifications: 'Show a notice when a transfer finishes.',
    sound: values.notifications ? '' : 'Turn on transfer notifications to use sound.' };

  function available(key) {
    return !managed && (key !== 'sound' || values.notifications);
  }

  function buildItem(item) {
    return {
      type: item.kind, id: item.key, enabled: available(item.key),
      title: labels[item.key], hint: hints[item.key],
      value: values[item.key], update: value => save(item.key, value)
    };
  }

  function renderItem(model) {
    if (model.type !== 'toggle') throw new Error('Unsupported preference');
    return checkbox(model.id, model.title, model.value, model.hint,
      !model.enabled, model.update);
  }

  return layout.map(buildItem).map(renderItem);
};
