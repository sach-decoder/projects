from semantic_router import Route
from semantic_router.encoders import FastEmbedEncoder
from semantic_router import IndexedRouter


banking_queries = Route(
    name='banking_queries', 
    utterances= [
        "What does the Code of Banking Practice say about how banks should treat their customers?",
        "How does CODI protect depositors if a bank fails?",
        "What are the responsibilities of financial services providers under FAIS?",
        "What rights do consumers have under the National Credit Act and Consumer Protection Act?",
        "What does POPIA say about how banks must handle and protect personal information?",
        "How can I request access to information held by Standard Bank?", 
        "Can my bank refuse to give me access to my banking information?",
        "What happens if I believe my bank has treated me unfairly?",
        "Am I entitled to compensation if my bank fails?",
        "What responsibilities does my bank have when handling a financial complaint?",
        "Can a financial services provider use my personal information for marketing without my consent?"
    ]
)

banking_actions = Route(
    name='banking_actions', 
    utterances = [
        "Can you check how much money I currently have in my account?",
        "What is my available account balance?",
        "How much would I be charged for transferring R2,500 to another account?",
        "Calculate the transaction fee for a payment of R5,000.",
        "What fees will I incur if I make an EFT?",
        "I would like to report and dispute a transaction on my account.",
        "There is a payment on my account that I don't recognise. Can you log a dispute?",
        "Can you help me file a complaint about an unauthorised debit?",
        "Please look up my account balance using my customer information.",
        "How much will it cost me to make a transfer from my account?"
    ]
)


encoder = FastEmbedEncoder(name="BAAI/bge-small-en-v1.5")

routes = [banking_queries, banking_actions]
router = IndexedRouter(encoder=encoder, routes=routes)

X = [
     # Banking queries (6)
    "What protection does the Code of Banking Practice offer customers?",
    "Can you explain how CODI protects my money?",
    "What are the consequences of breaching FAIS regulations?",
    "What rights do I have when entering into a credit agreement?",
    "Under what circumstances can a bank share my personal information?",
    "How do I formally request access to information held by my bank?",

    # Banking actions (6)
    "Could you retrieve the balance associated with my customer account?",
    "How much would a transfer of R3,500 cost me?",
    "I noticed an unfamiliar debit on my account and want to report it.",
    "Can you calculate the fees for transferring R1,200?",
    "Please check how much money is available in my account.",
    "I want to formally log a complaint about a transaction I didn't authorise.",

    # None (6)
    "Can you explain how machine learning works?",
    "Who won the most recent Rugby World Cup?",
    "Write me a Python function that sorts a list.",
    "What is the capital city of Australia?",
    "Can you recommend some good science fiction movies?",
    "How does photosynthesis work?"
]

y = ['banking_queries'] * 6 + [banking_actions] * 6 + ['None'] * 6
router.fit(X=X, y=y)

print(router("Can you explain how CODI protects my money?"))

# if the query does not surpass the threshold, the query will be routed to the chatbot
# the chatbot will be our defualt
# router.confidence_threshold = 0.4
