# Prompt: Generate a synthetic relational banking database

Copy the prompt below into an LLM when you want it to design and generate the project's sample database.

---

## Role and objective

Act as a senior data engineer. Design a small, normalized SQLite database and deterministic seed data for **exactly 100 unique synthetic customers** for a South African banking-assistant portfolio project. The data must support safe demonstrations of balance enquiries, sample transfer-fee calculations, and transaction-dispute logging.

This is a fictional simulation. Do not connect to, imitate access to, or imply authorization for any real bank or bank account. Do not use real people's data, real identity numbers, real account numbers, or contact details that could reach a real person.

## Project context

The project, ZA-BankEval, is intended to demonstrate both a banking assistant and a separate evaluation system. The practical guide describes:

- A retrieval-augmented knowledge chatbot that answers banking, regulatory, fee, fraud, and dispute questions from trusted South African documents, cites sources, and escalates when it cannot safely answer.
- A simulated banking agent with only three initial operations: balance enquiry, sample fee calculation, and dispute logging.
- An intent router that distinguishes knowledge questions from banking actions and should ultimately support human escalation.
- Evaluation of factual accuracy, groundedness, citations, regulatory correctness, privacy, safety/abstention, agent behavior, fairness, and South African language performance.
- SQLite as a suggested local database.

Current repository contents relevant to this task:

- `documents/` contains `code_of_banking_practice.pdf`, `CODI.pdf`, `FAIS.pdf`, `NCA_CPA.pdf`, `POPIA.pdf`, and `Standard_Bank_Access_to_Information.pdf`. These are knowledge-base references, **not customer records**.
- `embeddings/embedding_create_and_store.py` loads PDFs with LangChain's `PyPDFLoader`, splits text into chunks (300 words with 30-word overlap), requests embeddings from Ollama using `mxbai-embed-large`, and stores documents in a Chroma collection named `banking_documents`.
- `semantic_router/router.py` defines `banking_queries` and `banking_actions` routes and example utterances. Its current low-confidence comment describes routing to the chatbot by default. Human escalation and executable banking operations are not yet implemented.

Treat this as a project snapshot, not a claim that the current code already implements a working agent or database. Keep customer/account data separate from the RAG corpus and never put customer data into the vector store.

## Database requirements

Use SQLite-compatible SQL and provide a normalized, relational design with primary keys, foreign keys, `NOT NULL` constraints, appropriate `CHECK` constraints, and useful indexes. Use integer minor units (cents) for money to avoid floating-point errors, and identify the currency as ZAR.

At minimum, create and seed these tables:

1. **customers** — exactly 100 distinct synthetic customers. Include an internal integer primary key, a unique fictional customer reference, given name, family name, preferred language, province, and created timestamp. Use plausible, varied South African names and provinces without stereotyping or assigning financial circumstances based on names, language, or province. Use a small, balanced mix of `en`, `af`, `zu`, and `xh` as preferred-language codes. Do not store national ID numbers, dates of birth, passwords, PINs, card numbers, or authentication secrets.
2. **accounts** — one or two accounts per customer, linked by a foreign key. Include a unique fictional account reference, account type, status, currency, and non-negative opening balance in cents. Ensure all customers have at least one account. Use only a few fictional account types and statuses.
3. **transactions** — a manageable, varied set of synthetic transactions linked to accounts, with a unique transaction reference, timestamp, transaction type, positive amount in cents, status, and short fictional description. Include enough eligible transfers and completed transactions to exercise fee calculations and dispute examples. Do not include real merchant details or payment-card data.
4. **disputes** — a small set of synthetic dispute cases linked to both a customer and a transaction, with a unique case reference, reason category, status, description, and created timestamp. Enforce that each disputed transaction belongs to an account owned by the linked customer. Seed both open and resolved examples, but do not imply that a real complaint was filed.
5. **fee_schedule** — a small, explicitly fictional fee schedule for sample local transfers, including effective dates and the values needed for a deterministic fee calculation (for example, fixed fee and/or basis-point rate, plus an optional cap). Clearly label it as demonstration-only and not a real bank tariff.

Define current account balance consistently as opening balance plus completed credits minus completed debits (or an equivalent documented ledger convention). Provide a SQLite view or a query that calculates the balance; do not seed a separately editable balance that can contradict the transaction ledger. Ensure no account's calculated balance is negative unless you explicitly add and justify an overdraft rule.

Use ISO-8601 timestamps in a consistent timezone convention. Use fictional references that are unique and clearly test-only. For any email fields you choose to add, use the reserved `.invalid` domain; preferably omit contact fields unless needed for the demo. Do not generate plausible national identity numbers or real-looking bank credentials.

## Functional and safety requirements

- A balance lookup must require a customer reference or another explicit synthetic test identifier and must return only that customer's accounts. Never allow a lookup to reveal another customer's data.
- Fee calculation must read the fictional fee schedule, document its formula and rounding rule, and identify the result as a sample estimate rather than an actual customer charge.
- Dispute logging must create a synthetic case linked to a transaction belonging to the authenticated/demo customer. Do not permit a user-supplied customer ID alone to act as proof of identity.
- The database is for local demonstration and evaluation only. Include a short note that real deployments need authentication, authorization, privacy controls, audit logging, retention rules, and security review.
- Do not add unnecessary tables, sensitive fields, or real banking functionality.

## Required output

Return the following in order:

1. A concise explanation of the schema, relationships, balance convention, and fee calculation.
2. One complete SQLite SQL script that creates tables, indexes, and any balance view, then inserts deterministic seed data. It must create **exactly 100 unique customers** and must be runnable from a fresh SQLite database without external packages.
3. A short set of representative SQL queries for:
   - counting and checking the 100 unique customers;
   - listing a customer's accounts and calculated balances;
   - calculating a sample transfer fee from the fee schedule;
   - logging and retrieving a dispute while checking customer ownership.
4. A validation section with SQL assertions or queries that check foreign-key integrity, uniqueness, customer/account coverage, valid transaction amounts and statuses, dispute ownership, and balance consistency. State the expected result for each check.

Do not silently omit rows to fit a response limit. If a single response cannot contain all seed data and validation, explicitly continue in numbered parts while preserving one complete, executable script.

## Final self-check

Before responding, verify that:

- There are exactly 100 customer rows with 100 distinct customer references.
- Every account references an existing customer, and every customer owns at least one account.
- Every transaction references an existing account.
- Every dispute references an existing transaction and its customer owns that transaction's account.
- The balance calculation uses completed transactions only and follows the stated credit/debit convention.
- All monetary values are integer cents in ZAR, and the sample fee formula and rounding are explicit.
- All data is fictional, non-sensitive, and clearly separated from regulatory source documents.
