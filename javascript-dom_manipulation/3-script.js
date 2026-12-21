const header = document.querySelector('header');

document.querySelector('#toggle_header').addEventListener('click', () => {
  if (header.classList.contains('red')) {
    header.className = 'green';
  } else {
    header.className = 'red';
  }
});
