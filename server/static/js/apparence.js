  const bouton = document.getElementById("ancien");
  const truc = document.getElementById("ancien_enre");

  bouton.addEventListener("click", () => {
    truc.classList.toggle("cache");
  });

const bouton_r = document.getElementById('start');
bouton_r.addEventListener('click', () => {
  bouton_r.style.display = 'none';
});