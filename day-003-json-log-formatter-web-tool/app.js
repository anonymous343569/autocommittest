document.getElementById('parse-button').addEventListener('click', () => {
  const jsonInput = document.getElementById('json-input').value;
  try {
    const logs = JSON.parse(jsonInput, (key, value) => {
      if (typeof value === 'string' && value.includes('\n')) {
        return value.split('\n').map(line => JSON.parse(line));
      }
      return value;
    });
    const outputDiv = document.getElementById('output');
    outputDiv.innerHTML = '';
    logs.forEach(log => {
      const logElement = document.createElement('div');
      logElement.textContent = JSON.stringify(log, null, 2);
      outputDiv.appendChild(logElement);
    });
  } catch (error) {
    alert('Invalid JSON input');
  }
});
