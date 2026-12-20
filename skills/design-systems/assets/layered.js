versions.layered = function notificationSettings(values, managed, save) {
  const layout = [{ key: 'notifications', kind: 'toggle' }];
  const labels = { notifications: 'Show transfer notifications' };
  const hints = { notifications: 'Show a notice when a transfer finishes.' };

  function available(key) {
    return !managed;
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
