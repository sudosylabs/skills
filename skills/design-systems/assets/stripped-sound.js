// Negative control. Replacing the shared checkbox loses label activation,
// the dependent explanation and the reason a command is unavailable.
versions['stripped-sound'] = function notificationSettings(values, managed, save) {
  return ['notifications', 'sound'].map(key => {
    const section = document.createElement('section');
    section.className = 'line';
    section.textContent = key === 'sound' ? 'Play a sound' : 'Show transfer notifications';
    const input = document.createElement('input');
    input.type = 'checkbox';
    input.checked = values[key];
    input.onchange = () => save(key, input.checked);
    section.append(input);
    return section;
  });
};
