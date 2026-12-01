
// CricketGenius - Live Matches Display

async function loadLiveMatches() {
    const container = document.getElementById("liveMatches");

    try {
        const response = await fetch("/api/live-matches");
        const data = await response.json();

        if (!response.ok) {
            throw new Error("Unable to load matches.");
        }

        container.innerHTML = "";

        if (data.demo) {
            const notice = document.createElement("p");
            notice.textContent = "Demo data only — scores are not real-time.";
            container.appendChild(notice);
        }

        data.matches.forEach(match => {
            const card = document.createElement("div");
            card.className = "result-card";

            const heading = document.createElement("h3");
            heading.textContent = `${match.team1} vs ${match.team2}`;

            const score1 = document.createElement("p");
            score1.textContent = `${match.team1}: ${match.score1}`;

            const score2 = document.createElement("p");
            score2.textContent = `${match.team2}: ${match.score2}`;

            const overs = document.createElement("p");
            overs.textContent = `Overs: ${match.overs}`;

            const type = document.createElement("p");
            type.textContent = `Match Type: ${match.match_type}`;

            const status = document.createElement("p");
            status.textContent = match.status;

            card.append(heading, score1, score2, overs, type, status);
            container.appendChild(card);
        });

    } catch (error) {
        container.textContent = "Unable to load match information.";
        console.error(error);
    }
}

loadLiveMatches();
