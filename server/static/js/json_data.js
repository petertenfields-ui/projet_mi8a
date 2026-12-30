// Charge un JSON et affiche son contenu en console
export function fetchJSONdata(jsonfile){
    fetch(jsonfile)
        .then(response =>{
            if (!response.ok){
                throw new Error(`HTTP error! Status: ${response.status}`);
            }
            return response.json();
        })
        .then(data => console.log(data))
        .catch(error => console.error("Failed to fetch data", error));
}
