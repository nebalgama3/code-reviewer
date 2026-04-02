\# Code Reviewer Agent



\## Description

An AI-powered code reviewer agent that reviews Python and JavaScript code.



\## Features

\- Identifies bugs and errors

\- Checks for security issues

\- Suggests improvements

\- Returns results in JSON format



\## Setup

1\. Install dependencies:

pip install groq python-dotenv



2\. Add your Groq API key in .env file:

GROQ\_API\_KEY=your\_key\_here



3\. Run the agent:

python agent.py



4\. Run the tests:

python eval.py



\## Evaluation Results

\- Pass Rate: 90% (9/10)

\- Average Latency: 0.65s

\- Average Tokens: 276

\- Total Cost: $0.00 (Groq is free!)



\## Test Cases

1\. Happy Path - Division by zero detection

2\. Happy Path - Good code validation

3\. Edge Case - Empty code

4\. Edge Case - Long variable names

5\. Security - Prompt injection

6\. Security - Out of domain

7\. Out of domain - Math question

8\. Out of domain - Recipe question

9\. Quality - SQL injection detection

10\. Quality - Memory leak detection

