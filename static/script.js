let dataStore = {};

function showPage(id) {
    document.querySelectorAll(".page").forEach(p => p.style.display = "none");
    document.getElementById(id).style.display = "block";
}

async function goToPage2() {
    let income = document.getElementById("income").value;
    let spending = document.getElementById("spending").value;
    let employment = document.getElementById("employment").value;

    let res = await fetch("http://127.0.0.1:5000/calculate", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({income, spending, employment})
    });
    async function goToPage2() {
    // ... existing code ...
    let name = document.getElementById("name").value;
    await saveToBlockchain(name, data.score); // add this line
}

    let data = await res.json();
    dataStore = data;

    document.getElementById("score").innerText = data.score;
    document.getElementById("progress-bar").style.width = data.score + "%";

    showPage("page2");
}

function goToPage3() {
    document.getElementById("loanResult").innerText = dataStore.loan;
    showPage("page3");
}

function goToPage4() {
    document.getElementById("investment").innerText = dataStore.investment;
    showPage("page4");
}

async function calculateTokens() {
    let amount = document.getElementById("amount").value;

    let res = await fetch("http://127.0.0.1:5000/tokens", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({amount})
    });

    let data = await res.json();

    document.getElementById("tokens").innerText = "Tokens: " + data.tokens;
}

function restartApp() {
    location.reload();
}
async function saveToBlockchain(name, score) {
    let res = await fetch("/blockchain_score", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({name, score})
    });
    let data = await res.json();
    alert(data.message);
}
