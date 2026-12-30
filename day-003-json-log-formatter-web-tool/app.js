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
