const API_URL = "http://127.0.0.1:8000/api/";

// check if already logged in when popup opens
document.addEventListener("DOMContentLoaded", () => {
    chrome.storage.local.get("token", (result) => {
        if (result.token) {
            showSaveSection();  // already logged in
        } else {
            showLoginSection(); // need to login
        }
    });

    // login button
    document.getElementById("loginBtn").addEventListener("click", async () => {
        let username = document.getElementById("username").value;
        let password = document.getElementById("password").value;

        let response = await fetch(API_URL + "token/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ username, password })
        });

        let data = await response.json();

        if (data.access) {
            // save token to chrome.storage
            chrome.storage.local.set({ token: data.access }, () => {
                showMessage("Logged in!", "green");
                showSaveSection();
            });
        } else {
            showMessage("Invalid credentials", "red");
        }
    });

    // save job button
    document.getElementById("saveBtn").addEventListener("click", async () => {
        chrome.storage.local.get("token", async (result) => {
            let token = result.token;

            let [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
            let url = tab.url;
            let title = tab.title;

            // extract company name
            let company_name = "Unknown Company";
            let linkedinMatch = title.match(/^.+?\|\s*(.+?)\s*\|\s*LinkedIn/i);
            let atMatch = title.match(/at ([^|\-–]+)/i);
            let dashMatch = title.match(/\|\s*([^|]+?)\s*\|/);

            if (linkedinMatch) company_name = linkedinMatch[1].trim();
            else if (atMatch) company_name = atMatch[1].trim();
            else if (dashMatch) company_name = dashMatch[1].trim();

            let response = await fetch(API_URL + "applications/", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": "Bearer " + token
                },
                body: JSON.stringify({ company_name, website: url, status: "PROCESSING" })
            });

            let data = await response.json();
            if (data.id) {
                showMessage("Job saved!");
            } else {
                showMessage("Failed to save");
            }
        });
    });

    // logout button
    document.getElementById("logoutBtn").addEventListener("click", () => {
        chrome.storage.local.remove("token", () => {
            showLoginSection();
            showMessage("Logged out", "gray");
        });
    });
});

function showLoginSection() {
    document.getElementById("loginSection").style.display = "block";
    document.getElementById("saveSection").style.display = "none";
}

function showSaveSection() {
    document.getElementById("loginSection").style.display = "none";
    document.getElementById("saveSection").style.display = "block";
}

function showMessage(msg, color) {
    let el = document.getElementById("message");
    el.textContent = msg;
    el.style.color = color;
}