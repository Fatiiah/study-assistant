const featureSelect = document.getElementById("feature");
const formFields = document.getElementById("form-fields");
const form = document.getElementById("ai-form");
const result = document.getElementById("result");
const submitBtn = document.getElementById("submit-btn");

const features = {
    quiz: [
        {
            name: "topic",
            label: "Enter your topic or study material",
            type: "textarea",
            placeholder: "Enter a topic..."
        },
        {
            name: "number_of_questions",
            label: "Number of questions",
            type: "number",
            value: 10
        }
    ],

    flashcards: [
        {
            name: "topic",
            label: "Enter your topic or study material",
            type: "textarea",
            placeholder: "Enter a topic..."
        },
        {
            name: "number_of_cards",
            label: "Number of flashcards",
            type: "number",
            value: 10
        }
    ],

    summary: [
        {
            name: "topic",
            label: "Enter your notes or topic",
            type: "textarea",
            placeholder: "Paste your notes here..."
        }
    ],

    "study-roadmap": [
        {
            name: "subject",
            label: "What do you want to study?",
            type: "text",
            placeholder: "e.g. Python programming"
        },
        {
            name: "goal",
            label: "What is your learning goal?",
            type: "textarea",
            placeholder: "Describe what you want to achieve..."
        },
        {
            name: "duration_weeks",
            label: "Duration (weeks)",
            type: "number",
            value: 4
        }
    ],

    "career-roadmap": [
        {
            name: "career",
            label: "Target career",
            type: "text",
            placeholder: "e.g. Data Scientist"
        },
        {
            name: "current_level",
            label: "Current experience level",
            type: "text",
            placeholder: "e.g. Beginner"
        },
        {
            name: "interests",
            label: "Your interests and existing skills",
            type: "textarea",
            placeholder: "Describe your interests and skills..."
        }
    ],

    resume: [
        {
            name: "resume_text",
            label: "Paste your resume",
            type: "textarea",
            placeholder: "Paste your resume text here..."
        },
        {
            name: "target_role",
            label: "Target job role",
            type: "text",
            placeholder: "e.g. Junior Data Analyst"
        }
    ]
};


function renderFields() {
    const selectedFeature = featureSelect.value;
    const fields = features[selectedFeature];

    formFields.innerHTML = "";

    fields.forEach(field => {
        const label = document.createElement("label");
        label.textContent = field.label;
        label.htmlFor = field.name;

        let input;

        if (field.type === "textarea") {
            input = document.createElement("textarea");
            input.placeholder = field.placeholder || "";
        } else {
            input = document.createElement("input");
            input.type = field.type;
            input.placeholder = field.placeholder || "";

            if (field.value !== undefined) {
                input.value = field.value;
            }

            if (field.type === "number") {
                input.min = 1;
                input.max = field.name === "number_of_cards" ? 50 :
                            field.name === "duration_weeks" ? 52 :
                            field.name === "number_of_questions" ? 30 : 100;
            }
        }

        input.id = field.name;
        input.name = field.name;
        input.required = true;

        formFields.appendChild(label);
        formFields.appendChild(input);
    });

    submitBtn.textContent = "Generate";
    result.textContent = "Your generated content will appear here.";
}


featureSelect.addEventListener("change", renderFields);


form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const selectedFeature = featureSelect.value;
    const fields = features[selectedFeature];

    const requestData = {};

    fields.forEach(field => {
        const input = document.getElementById(field.name);

        requestData[field.name] = field.type === "number"
            ? Number(input.value)
            : input.value.trim();
    });

    submitBtn.disabled = true;
    submitBtn.textContent = "Generating...";
    result.textContent = "Please wait while StudyMate AI generates your content...";

    try {
        const endpoint = `http://127.0.0.1:8000/${selectedFeature}/${
            selectedFeature === "resume" ? "review" : "generate"
        }`;

        const response = await fetch(endpoint, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(requestData)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Something went wrong.");
        }

        result.innerHTML = DOMPurify.sanitize(
             marked.parse(data.result)
            );

    } catch (error) {
        result.textContent = `Error: ${error.message}`;

    } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = "Generate";
    }
});


renderFields();
