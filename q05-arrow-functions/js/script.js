// 1. Simple Function
const add = (a, b) => a + b;

const demoSimple = () => {
    const result = add(5, 10);
    document.getElementById("res-simple").innerHTML = "<strong>Result:</strong> " + result;
};

// 2. Array map()
const demoMap = () => {
    const numbers = [1, 2, 3, 4];
    const doubled = numbers.map(num => num * 2);
    document.getElementById("res-map").innerHTML = `<strong>Original:</strong> [${numbers}] <br> <strong>Doubled:</strong> [${doubled}]`;
};

// 3. Callback Example
const demoCallback = () => {
    const resDiv = document.getElementById("res-callback");
    resDiv.innerHTML = "<strong>Waiting...</strong>";
    
    setTimeout(() => {
        resDiv.innerHTML = "<strong>Callback executed after 1 second!</strong>";
    }, 1000);
};
