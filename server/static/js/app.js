//TODO: Make it so that the data is only starting to be sent/recorded when the user presses start
import {run} from "./waves.js";
import { displayRecordings } from "./apparence.js";

// État de l'enregistrement en cours
let is_recording = false;
let start_time = null;
let observations = [];
let recName = "";

const bouton = document.getElementsByName("save")[0];
const stop = document.getElementsByName("arreter")[0];
console.log("Save element:", bouton);
console.log("Stop element:", stop);
// WebSockets : contrôle/flux visuel et sauvegarde
const socket = new WebSocket(`ws://${window.location.host}/ws/visual`);
const saveSocket = new WebSocket(`ws://${window.location.host}/ws`);

let playbackTimers = [];
function stopReplay(){// Annule les timers de lecture en cours
    playbackTimers.forEach(timer => 
        clearTimeout(timer)
    );
    playbackTimers = [];
}
function replayRecording(observations){// Rejoue les observations selon leur écart temporel
    stopReplay();
    if (!observations || observations.length === 0){
        console.warn("recording is empty");
        return ;
    }
    const firstTimeStamp = observations[0].timestamp;
    observations.forEach(observation => {
        const delay = observation.timestamp - firstTimeStamp;
        const timer = setTimeout(()=>run(observation), delay);
        playbackTimers.push(timer);
    });
    
}
async function loadRecording(id){// Charge et rejoue un enregistrement par id
    try {
        const response = await fetch("/api/recordings/"+id);
        if (!response.ok){
            throw new Error("enregistrement"+ id +"non trouvé");
        }
        const data = await response.json();
        replayRecording(data.observations);
    }
    catch (error){
        console.error("error loading record", error);
    }
}
async function loadRecordings(){// Récupère la liste des enregistrements pour l'UI
    try {
        const response = await fetch("/api/recordings");
        if (!response.ok){
            throw new Error("enregistrement non trouvé");
        }
        const data = await response.json();
        console.log("data:",data);
        console.log("nb enregistrements:",data.count);
        console.log("obs:",data.recordings);
        displayRecordings(data.recordings, loadRecording);
    }
    catch(error){
        console.error("erreur",error);
    }
}
document.addEventListener("DOMContentLoaded", () => {
    loadRecordings();
})
function startRecording(){// Initialise et notifie le début d'enregistrement
    console.log("ici");
    if (saveSocket.readyState !== WebSocket.OPEN) return;
    recName = document.getElementsByName("nom")[0]?.value.trim()||"untitled";
    observations = [];
    start_time = Date.now();
    is_recording = true;
    saveSocket.send(JSON.stringify({
        type:"start",
        name:recName
    }));
    console.log("recording has started minasama");
}
function saveRecording(){// Calcule la durée et envoie les données à sauvegarder
    if (!is_recording||saveSocket.readyState!==WebSocket.OPEN) return;
    const duration = (Date.now() - start_time)/1000;    
    is_recording = false;
    console.log("save_obs:",observations);
    saveSocket.send(JSON.stringify({
        type:"save",
        name:recName,
        duration:duration,
        observations : observations
    }));
    console.log("recording stopped");
}
if (bouton){
    
bouton.addEventListener("click",startRecording);
console.log("bouton is gut");
}else{
    console.error("pas de bouton");
}
stop.addEventListener("click", saveRecording);
socket.onopen = () => {
    console.log("stuff1");
};
const button = document.getElementById("start");
let quietTimer = undefined;

button.addEventListener('click', () => {
    socket.send(
        "start"
    );
});
const bouton_pause = document.getElementById("pause");
bouton_pause.addEventListener("click", () => {
    socket.send("stop");
});
socket.onmessage = (event) =>{
    const audio = JSON.parse(event.data);
    if (audio.status){
        console.log("just status", audio);
        return;
    }
    button.style.display = "none";
    clearTimeout(quietTimer);
    quietTimer = setTimeout(()=>button.style.display = "", 500);
    //test:
    console.log("bien reçu", audio);
    // appeler la fonction pour dessiner
    run(audio);
    console.log("Do you go here?");
    console.log(is_recording);
    if (is_recording){
        
        observations.push({
            ...audio,
            timestamp: Date.now()
        });
        console.log("observations:",observations);
    }
};
socket.onerror = (error) => {
    console.log('erreur', error);
}
socket.onclose = () => {
    console.log("ferme");
};
// Pour garder le lien avec le browser ouvert (voir visualisation dans api/websocket.py)
setInterval(() => {
    if (socket.readyState === WebSocket.OPEN){
        socket.send('ping');
    }
}, 20000);

