let chart;
let labels = [];
let values = [];

function initChart() {
    const ctx = document.getElementById("genChart").getContext("2d");
    chart = new Chart(ctx, {
    type: "line",
    data: {
        labels: labels,
        datasets: [{
            label: "Generation (MWh)",
            data: values,
            borderWidth: 2,
            borderColor: "#4da3ff",
            backgroundColor: "rgba(77, 163, 255, 0.15)",
            tension: 0.4,
            fill: true,
            pointRadius: 4
        }]
    },
    options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                labels: {
                    color: "#ffffff"
                }
            }
        },
        scales: {
            x: {
                ticks: { color: "#cfd8dc" },
                grid: { color: "rgba(255,255,255,0.05)" }
            },
            y: {
                ticks: { color: "#cfd8dc" },
                grid: { color: "rgba(255,255,255,0.05)" }
            }
        }
    }
});
}


function fetchLiveData() {
    fetch("/api/plant-data")
        .then(res => res.json())
        .then(data => {
            document.getElementById("generation").innerText =
                data.generation + " MWh";
            document.getElementById("plf").innerText =
                data.plf + " %";
            document.getElementById("fuel").innerText =
                data.fuel_rate + " kg/MWh";
            document.getElementById("time").innerText =
                "Last updated: " + data.timestamp;

            labels.push(data.timestamp.split(" ")[1]);
            values.push(data.generation);

            if (labels.length > 20) {
                labels.shift();
                values.shift();
            }

            chart.update();
        });
}

function loadHistory() {
    fetch("/api/history")
        .then(res => res.json())
        .then(data => {
            labels.length = 0;
            values.length = 0;

            data.forEach(item => {
                labels.push(item.timestamp.split(" ")[1]);
                values.push(item.generation);
            });

            chart.update();
        });
}

initChart();
loadHistory();
fetchLiveData();
setInterval(fetchLiveData, 5000);
