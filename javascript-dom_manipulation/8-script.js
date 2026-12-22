document.addEventListener('DOMContentLoaded', () => {
  fetch('https://hellosalut.stefanbohacek.com/?lang=fr')
    .then(response => {
      if (!response.ok) {
        throw new Error('HTTP error: ' + response.status);
      }
      return response.json();
    })
    .then(data => {
      document.querySelector('#hello').textContent = data.hello;
    })
    .catch(error => {
      console.error('Error fetching translation:', error);
    });
});
