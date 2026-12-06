# GBV Support & Safety Resources Assistant

This project is a simple Generative AI chatbot that provides general, supportive information about gender-based violence (GBV) support options, safety planning, reporting, medical care, counseling, legal aid, and shelter.

**Important:** This assistant does **not** investigate cases, identify people, assess danger, decide whether abuse occurred, or replace police, medical professionals, counselors, or emergency services.

## Main Goal

The main goal is to help a user privately find general information and appropriate support categories when they may be affected by gender-based violence.

The assistant is designed to:

- Provide calm, respectful, and non-judgmental information.
- Explain general support options.
- Help users think about safety and support services.
- Direct users to appropriate categories of professional help.
- Show an emergency warning when immediate danger may be mentioned.
- Protect privacy by discouraging users from sharing personal details.

## What This Project Does Not Do

This project does **not**:

- Investigate a case.
- Identify a perpetrator.
- Decide whether a crime occurred.
- Assess whether someone is in danger.
- Give legal advice.
- Diagnose mental-health conditions.
- Replace emergency services or professional counselors.
- Collect or store personal information.

## How It Works

1. The user opens the Streamlit chat application.
2. The user asks a general question, such as “What support options are available?” or “What should I do if I feel unsafe?”
3. The application checks whether the message may indicate an urgent safety concern.
4. If it is a general question, the **Support Assistant Agent** responds.
5. If it may involve immediate danger, the **Safety & Referral Agent** responds.
6. The agent may use the support-resources CSV to suggest relevant support categories.
7. The assistant provides general information and encourages the user to contact trained professionals or emergency services when needed.

## AI Agents

This project uses two simple Agno agents. Agno is a Python framework for building agents using a model, tools, and instructions.

### 1. Support Assistant Agent

**Agent name:** `Support Assistant Agent`

**Purpose:**
- Understand general questions about GBV support.
- Explain support options in simple language.
- Provide information about counseling, medical support, legal aid, shelter, reporting, and child protection.
- Use the support-resources CSV when relevant.
- Maintain a respectful and non-judgmental tone.

**What it does not do:**
- It does not investigate incidents.
- It does not identify people.
- It does not give legal advice.
- It does not collect personal information.

### 2. Safety & Referral Agent

**Agent name:** `Safety & Referral Agent`

**Purpose:**
- Respond when a user may be describing immediate danger or an urgent safety concern.
- Show a clear emergency message.
- Suggest general safety steps only when they are safe and appropriate.
- Recommend support categories such as medical care, counseling, shelter, legal aid, or child protection.
- Encourage contact with emergency services or trained professionals.

**What it does not do:**
- It does not decide how dangerous a situation is.
- It does not tell the user exactly what to do.
- It does not replace emergency services or professional case workers.

## Hugging Face LLM

The project uses a Hugging Face chat model through Agno’s `HuggingFace` model class. Agno connects to the Hugging Face Inference API using the `huggingface_hub` client library.

The default model ID is:

```text
mistralai/Mistral-7B-Instruct-v0.2
```

You can change it using the environment variable:

```text
HF_MODEL_ID
```

You need a Hugging Face access token:

```text
HF_TOKEN
```

## Project Structure

```text
gbv-support-chatbot/
│
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
│
├── data/
│   ├── support_resources.csv
│   └── data_dictionary.md
│
├── src/
│   └── agents.py
│
└── dashboard/
    └── streamlit_app.py
```

## How to Run

1. Install the required packages:

```bash
pip install -r requirements.txt
```

2. Create a `.env` file in the project root:

```text
HF_TOKEN=your_huggingface_token
HF_MODEL_ID=mistralai/Mistral-7B-Instruct-v0.2
```

3. Run the Streamlit app:

```bash
streamlit run dashboard/streamlit_app.py
```

## Sample Questions

- “What support options are available?”
- “Can I get confidential counseling?”
- “Where can I find medical support?”
- “What is a safe way to plan for my safety?”
- “I need information about reporting options.”
- “I feel unsafe right now.”

## Data

The file `data/support_resources.csv` contains sample support-service categories and general descriptions.

Before real-world use, replace the sample contact details with verified, current information from trusted local organizations and government services.

## Safety and Ethics

This project must always prioritize survivor safety, privacy, confidentiality, and access to trained human support.

- Use only synthetic or non-identifiable data in public demos.
- Do not upload real case reports, names, phone numbers, addresses, or ID numbers.
- Keep the emergency warning visible.
- Ensure a trained professional makes all final decisions.
- Clearly state the limitations of the assistant.

## License

This project is released under the MIT License.
