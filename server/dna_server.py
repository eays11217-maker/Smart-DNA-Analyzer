from flask import Flask, request, jsonify
import difflib

app = Flask(__name__)

# Reference DNA = التسلسل السليم الثابت
REFERENCE_DNA = "ATGCCGTTAACCGGTT"

# Simulated risk markers
RISK_MARKERS = {
    "CGCGCG": "High Risk Marker",
    "TTTTGG": "Medium Risk Marker",
    "GATA": "Low Risk Marker"
}


def clean_sequence(seq):
    return seq.upper().replace(" ", "").replace("\n", "")


def validate_sequence(seq):
    valid_bases = {"A", "T", "C", "G"}
    return all(base in valid_bases for base in seq)


def gc_content(seq):
    if len(seq) == 0:
        return 0
    return ((seq.count("G") + seq.count("C")) / len(seq)) * 100


def at_content(seq):
    if len(seq) == 0:
        return 0
    return ((seq.count("A") + seq.count("T")) / len(seq)) * 100


def find_risk_markers(seq):
    found = []

    for marker in RISK_MARKERS:
        if marker in seq:
            found.append(marker)

    return found


def detect_mutations(reference, sample):
    matcher = difflib.SequenceMatcher(None, reference, sample)
    mutations = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():

        if tag == "replace":
            mutations.append({
                "type": "Substitution",
                "position": i1 + 1,
                "from": reference[i1:i2],
                "to": sample[j1:j2]
            })

        elif tag == "insert":
            mutations.append({
                "type": "Insertion",
                "position": i1 + 1,
                "inserted": sample[j1:j2]
            })

        elif tag == "delete":
            mutations.append({
                "type": "Deletion",
                "position": i1 + 1,
                "deleted": reference[i1:i2]
            })

    return mutations


def similarity_score(reference, sample):
    matcher = difflib.SequenceMatcher(None, reference, sample)
    return matcher.ratio() * 100


def classify_risk(mutations, markers, similarity):
    mutation_count = len(mutations)

    if "CGCGCG" in markers:
        return "High Risk"

    if mutation_count >= 5 or similarity < 70:
        return "High Risk"

    if mutation_count >= 2 or similarity < 90:
        return "Medium Risk"

    if mutation_count == 1:
        return "Low Risk"

    return "Normal"


def analyze_dna(sample_sequence):
    reference_sequence = clean_sequence(REFERENCE_DNA)
    sample_sequence = clean_sequence(sample_sequence)

    if sample_sequence == "":
        return {"error": "Sample DNA sequence is empty."}

    if not validate_sequence(sample_sequence):
        return {"error": "Invalid Sample DNA. Use only A, T, C, G."}

    mutations = detect_mutations(reference_sequence, sample_sequence)
    markers = find_risk_markers(sample_sequence)
    similarity = similarity_score(reference_sequence, sample_sequence)
    risk_level = classify_risk(mutations, markers, similarity)

    return {
        "reference_sequence": reference_sequence,
        "sample_sequence": sample_sequence,
        "reference_length": len(reference_sequence),
        "sample_length": len(sample_sequence),
        "gc_content": round(gc_content(sample_sequence), 2),
        "at_content": round(at_content(sample_sequence), 2),
        "similarity_score": round(similarity, 2),
        "mutation_count": len(mutations),
        "mutations": mutations,
        "risk_markers": markers,
        "risk_level": risk_level
    }


@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Smart DNA Analyzer</title>

        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f2f5f9;
                padding: 30px;
            }

            .box {
                background: white;
                padding: 25px;
                border-radius: 14px;
                max-width: 850px;
                margin: auto;
                box-shadow: 0 4px 15px rgba(0,0,0,0.12);
            }

            h2 {
                text-align: center;
                color: #1f3c88;
                margin-bottom: 25px;
            }

            .reference {
                background: #eef5ff;
                padding: 14px;
                border-radius: 8px;
                margin-bottom: 18px;
                font-family: monospace;
                font-size: 16px;
                border-left: 5px solid #1f3c88;
            }

            label {
                font-weight: bold;
                color: #333;
            }

            input {
                width: 100%;
                padding: 13px;
                font-size: 16px;
                margin-top: 10px;
                margin-bottom: 15px;
                border: 1px solid #ccc;
                border-radius: 8px;
            }

            button {
                width: 100%;
                padding: 13px;
                font-size: 17px;
                cursor: pointer;
                background: #1f3c88;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
            }

            button:hover {
                background: #162d66;
            }

            .result {
                margin-top: 25px;
            }

            .status-card {
                padding: 18px;
                border-radius: 12px;
                margin-bottom: 18px;
                color: white;
                text-align: center;
                font-size: 22px;
                font-weight: bold;
            }

            .normal {
                background: #198754;
            }

            .low {
                background: #20c997;
            }

            .medium {
                background: #ffc107;
                color: #222;
            }

            .high {
                background: #dc3545;
            }

            .grid {
                display: grid;
                grid-template-columns: repeat(2, 1fr);
                gap: 12px;
                margin-bottom: 18px;
            }

            .card {
                background: #f8f9fc;
                padding: 15px;
                border-radius: 10px;
                border-left: 5px solid #1f3c88;
            }

            .card-title {
                font-size: 14px;
                color: #666;
                margin-bottom: 6px;
            }

            .card-value {
                font-size: 20px;
                font-weight: bold;
                color: #222;
                word-break: break-word;
            }

            .section {
                background: #f8f9fc;
                padding: 15px;
                border-radius: 10px;
                margin-bottom: 15px;
            }

            .section h3 {
                margin-top: 0;
                color: #1f3c88;
            }

            table {
                width: 100%;
                border-collapse: collapse;
                margin-top: 10px;
                background: white;
            }

            th, td {
                border: 1px solid #ddd;
                padding: 10px;
                text-align: center;
            }

            th {
                background: #1f3c88;
                color: white;
            }

            .empty {
                color: #198754;
                font-weight: bold;
            }

            .error {
                background: #ffe5e5;
                color: #b00020;
                padding: 15px;
                border-radius: 10px;
                font-weight: bold;
                margin-top: 20px;
            }

            @media (max-width: 700px) {
                .grid {
                    grid-template-columns: 1fr;
                }
            }
        </style>
    </head>

    <body>
        <div class="box">
            <h2>Smart DNA Pattern Analyzer</h2>

            <p><b>Reference DNA Sequence:</b></p>
            <div class="reference">ATGCCGTTAACCGGTT</div>

            <label>Enter Sample DNA Sequence:</label>
            <input id="sampleInput" placeholder="Example: ATGACGTTAACCGGTT">

            <button onclick="analyzeDNA()">Analyze DNA</button>

            <div id="resultBox" class="result"></div>
        </div>

        <script>
            function getRiskClass(risk) {
                if (risk === "Normal") return "normal";
                if (risk === "Low Risk") return "low";
                if (risk === "Medium Risk") return "medium";
                if (risk === "High Risk") return "high";
                return "medium";
            }

            function buildMutationsTable(mutations) {
                if (!mutations || mutations.length === 0) {
                    return "<p class='empty'>No mutations detected.</p>";
                }

                let rows = "";

                mutations.forEach((m, index) => {
                    let details = "";

                    if (m.type === "Substitution") {
                        details = "From " + m.from + " to " + m.to;
                    } else if (m.type === "Insertion") {
                        details = "Inserted: " + m.inserted;
                    } else if (m.type === "Deletion") {
                        details = "Deleted: " + m.deleted;
                    }

                    rows += `
                        <tr>
                            <td>${index + 1}</td>
                            <td>${m.type}</td>
                            <td>${m.position}</td>
                            <td>${details}</td>
                        </tr>
                    `;
                });

                return `
                    <table>
                        <tr>
                            <th>#</th>
                            <th>Mutation Type</th>
                            <th>Position</th>
                            <th>Details</th>
                        </tr>
                        ${rows}
                    </table>
                `;
            }

            function buildMarkers(markers) {
                if (!markers || markers.length === 0) {
                    return "<p class='empty'>No risk markers found.</p>";
                }

                return "<p><b>Detected Markers:</b> " + markers.join(", ") + "</p>";
            }

            function displayResult(data) {
                let resultBox = document.getElementById("resultBox");

                if (data.error) {
                    resultBox.innerHTML = `<div class="error">${data.error}</div>`;
                    return;
                }

                let riskClass = getRiskClass(data.risk_level);

                resultBox.innerHTML = `
                    <div class="status-card ${riskClass}">
                        Risk Level: ${data.risk_level}
                    </div>

                    <div class="grid">
                        <div class="card">
                            <div class="card-title">Similarity Score</div>
                            <div class="card-value">${data.similarity_score}%</div>
                        </div>

                        <div class="card">
                            <div class="card-title">Mutation Count</div>
                            <div class="card-value">${data.mutation_count}</div>
                        </div>

                        <div class="card">
                            <div class="card-title">GC Content</div>
                            <div class="card-value">${data.gc_content}%</div>
                        </div>

                        <div class="card">
                            <div class="card-title">AT Content</div>
                            <div class="card-value">${data.at_content}%</div>
                        </div>

                        <div class="card">
                            <div class="card-title">Reference Length</div>
                            <div class="card-value">${data.reference_length}</div>
                        </div>

                        <div class="card">
                            <div class="card-title">Sample Length</div>
                            <div class="card-value">${data.sample_length}</div>
                        </div>
                    </div>

                    <div class="section">
                        <h3>DNA Sequences</h3>
                        <p><b>Reference:</b> ${data.reference_sequence}</p>
                        <p><b>Sample:</b> ${data.sample_sequence}</p>
                    </div>

                    <div class="section">
                        <h3>Detected Mutations</h3>
                        ${buildMutationsTable(data.mutations)}
                    </div>

                    <div class="section">
                        <h3>Risk Markers</h3>
                        ${buildMarkers(data.risk_markers)}
                    </div>
                `;
            }

            function analyzeDNA() {
                let sampleDNA = document.getElementById("sampleInput").value;

                document.getElementById("resultBox").innerHTML =
                    "<p><b>Analyzing DNA sequence...</b></p>";

                fetch("/analyze", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        sample: sampleDNA
                    })
                })
                .then(response => response.json())
                .then(data => {
                    displayResult(data);
                })
                .catch(error => {
                    document.getElementById("resultBox").innerHTML =
                        `<div class="error">${error}</div>`;
                });
            }
        </script>
    </body>
    </html>
    """


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data received."})

    if "sample" not in data:
        return jsonify({"error": "No Sample DNA received."})

    sample = data["sample"]
    result = analyze_dna(sample)

    return jsonify(result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False)