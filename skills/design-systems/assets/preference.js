// Shared by the two baselines and both modifications.
// Own the label, optional description, real disabled state and event delivery.
const versions = {};
function checkbox(id, title, checked, explanation, disabled, change) {
  const section = document.createElement('section');
  section.className = 'line';
  const text = document.createElement('div');
  const label = document.createElement('label');
  label.htmlFor = id;
  label.textContent = title;
  text.append(label);
  const input = document.createElement('input');
  input.id = id;
  input.type = 'checkbox';
  input.checked = checked;
  input.disabled = disabled;
  if (explanation) {
    const hint = document.createElement('small');
    hint.id = id + '-description';
    hint.textContent = explanation;
    input.setAttribute('aria-describedby', hint.id);
    text.append(hint);
  }
  input.onchange = () => change(input.checked);
  section.append(text, input);
  return section;
}
