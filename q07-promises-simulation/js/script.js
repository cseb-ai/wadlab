const fetchData = (shouldSucceed) => {
    return new Promise((resolve, reject) => {
        setTimeout(() => {
            if (shouldSucceed) {
                resolve("Data fetched successfully from server!");
            } else {
                reject("Error: Failed to connect to server.");
            }
        }, 2000); // 2 second simulation
    });
};

const simulate = (shouldSucceed) => {
    const outputDiv = document.getElementById("output");
    outputDiv.className = "output-box loading";
    outputDiv.innerText = "Fetching data... (Please wait 2 seconds)";

    fetchData(shouldSucceed)
        .then((message) => {
            outputDiv.className = "output-box success";
            outputDiv.innerText = message;
        })
        .catch((error) => {
            outputDiv.className = "output-box error";
            outputDiv.innerText = error;
        });
};
