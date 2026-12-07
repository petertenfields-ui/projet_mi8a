  const bouton = document.getElementById("ancien");
  const truc = document.getElementById("ancien_enre");

  bouton.addEventListener("click", () => {
    truc.classList.toggle("cache");
  });