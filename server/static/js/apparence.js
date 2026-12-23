  const bouton = document.getElementById("ancien");
  const truc = document.getElementById("ancien_enre");
  
  bouton.addEventListener("click", () => {
    truc.classList.toggle("cache");
  });

  export function displayRecordings(info, onOpen){
    let box = "<table width = '100%'>";
    console.log("prob her?");
    for (const recording of info){
      box += "<tr><td>"+recording.name+"| Duration:"+ recording.duration+"s</td><td align = 'right'><button class = 'enregistrement' data-id = "+recording.id+">Open</button></td></tr>";
    }
    console.log("or her?");
    box += "</table>";
    document.getElementById("recordBox").innerHTML = box;
    document.querySelectorAll(".enregistrement").forEach(button => {
      button.addEventListener("click", () => {
        onOpen(button.dataset.id);
      });
    });
  }

const bouton_r = document.getElementById('start');
bouton_r.addEventListener('click', () => {
  bouton_r.style.display = 'none';
  document.getElementById("recordBox").style.display = "none";
});

const button = document.getElementById("ancien");
document.getElementById("recordBox").style.display = "none";
button.addEventListener("click", () => {
  document.getElementById("recordBox").style.display = "block";
})