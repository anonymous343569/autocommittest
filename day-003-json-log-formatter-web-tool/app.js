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

document.getElementById('filter-info').addEventListener('click', () => {
  filterLogs('INFO');
});

document.getElementById('filter-warn').addEventListener('click', () => {
  filterLogs('WARN');
});

document.getElementById('filter-error').addEventListener('click', () => {
  filterLogs('ERROR');
});

document.getElementById('search-input').addEventListener('input', () => {
  searchLogs();
});

document.getElementById('load-sample').addEventListener('click', () => {
  const sampleJson = `[
    {"level": "INFO", "message": "This is an info message"},
    {"level": "WARN", "message": "This is a warning message"},
    {"level": "ERROR", "message": "This is an error message"}
  ]`;
  document.getElementById('json-input').value = sampleJson;
});

document.getElementById('copy-filtered').addEventListener('click', () => {
  const outputDiv = document.getElementById('output');
  const filteredLogs = Array.from(outputDiv.children).map(child => child.textContent).join('\n');
  const tempTextArea = document.createElement('textarea');
  tempTextArea.value = filteredLogs;
  document.body.appendChild(tempTextArea);
  tempTextArea.select();
  document.execCommand('copy');
  document.body.removeChild(tempTextArea);
  alert('Filtered JSON copied to clipboard');
});

function filterLogs(level) {
  const logs = JSON.parse(document.getElementById('json-input').value);
  const outputDiv = document.getElementById('output');
  outputDiv.innerHTML = '';
  logs.forEach(log => {
    if (log.level === level) {
      const logElement = document.createElement('div');
      logElement.textContent = JSON.stringify(log, null, 2);
      outputDiv.appendChild(logElement);
    }
  });
}

function searchLogs() {
  const searchValue = document.getElementById('search-input').value.toLowerCase();
  const logs = JSON.parse(document.getElementById('json-input').value);
  const outputDiv = document.getElementById('output');
  outputDiv.innerHTML = '';
  logs.forEach(log => {
    if (JSON.stringify(log).toLowerCase().includes(searchValue)) {
      const logElement = document.createElement('div');
      logElement.textContent = JSON.stringify(log, null, 2);
      outputDiv.appendChild(logElement);
    }
  });
}
