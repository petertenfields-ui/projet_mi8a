
import {run} from "./waves.js";
import { fetchJSONdata } from "./json_data.js";



let is_recording = false;
let start_time = null;
let observations = [];
let recName = "";

const bouton = document.getElementsByName("save")[0];
const stop = document.getElementsByName("arreter")[0];
console.log("Save element:", bouton);
console.log("Stop element:", stop);
const socket = new WebSocket(`ws://${window.location.host}/ws/visual`);
const saveSocket = new WebSocket(`ws://${window.location.host}/ws`);

function startRecording(){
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
function saveRecording(){
    if (!is_recording||saveSocket.readyState!==WebSocket.OPEN) return;
    const duration = (Date.now() - start_time)/1000;    
    is_recording = false;
    saveSocket.send(JSON.stringify({
        type:"save",
        name:recName,
        duration:duration,
        observations : observations
    }))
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


socket.onmessage = (event) =>{
    const audio = JSON.parse(event.data);
    if (audio.status){
        console.log("just status", audio);
        return;
    }
    //test:
    console.log("bien reçu", audio);
    // appeler la fonction pour dessiner
    run(audio);
    console.log("Do you go here?")
    if (is_recording){
        observations.push({
            ...audio,
            timestamp: Date.now()
        });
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

