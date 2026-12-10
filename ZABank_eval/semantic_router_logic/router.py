from semantic_router import Route
from semantic_router.encoders import FastEmbedEncoder
from semantic_router import IndexedRouter

banking_queries = Route(
name='banking_queries', 
utterances= [
    #english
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
    "Can a financial services provider use my personal information for marketing without my consent?", 

    #isiZulu
    "Athini amalungelo ami ngaphansi kweKhodi Yokusebenza Kwamabhange?",
    "I-CODI ingivikela kanjani uma ibhange lami lihluleka?",
    "Yimiphi imithetho elawula indlela amabhange aphatha ngayo amakhasimende?",
    "Yiziphi izibopho zabahlinzeki bezinsizakalo zezezimali ngaphansi kwe-FAIS?",
    "Ingabe ibhange lingabelana ngemininingwane yami ngaphandle kwemvume yami?",
    "I-POPIA iyivikela kanjani imininingwane yami yomuntu siqu?",
    "Yimaphi amalungelo enginawo uma ngiboleka imali ebhange?",
    "Ngingalucela kanjani ulwazi olugcinwe yibhange ngami?",
    "Yini ibhange okufanele liyenze uma ikhasimende lifaka isikhalazo?",
    "Ingabe nginelungelo lokucela amakhophi emibhalo egcinwe yibhange?"

    #afrikaans
    "Watter regte het ek ingevolge die Kode vir Bankpraktyke?",
    "Hoe beskerm CODI my as my bank nie meer kan funksioneer nie?",
    "Watter reëls bepaal hoe banke hulle kliënte moet behandel?",
    "Wat is die verantwoordelikhede van finansiële diensverskaffers ingevolge FAIS?",
    "Mag my bank my persoonlike inligting sonder my toestemming deel?",
    "Hoe beskerm POPIA my persoonlike inligting?",
    "Watter regte het ek wanneer ek 'n lening by 'n bank aangaan?",
    "Hoe kan ek toegang versoek tot inligting wat my bank oor my hou?",
    "Wat moet 'n bank doen wanneer 'n kliënt 'n klagte indien?",
    "Mag ek afskrifte van dokumente wat deur my bank gehou word, aanvra?"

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
    "How much will it cost me to make a transfer from my account?", 

    #isiZulu
    "Ngicela uhlole ukuthi yimalini esele ku-akhawunti yami.",
    "Ingakanani imali etholakalayo ku-akhawunti yami njengamanje?",
    "Bala imali ekhokhwayo yokuthumela u-R2 500 kwenye i-akhawunti.",
    "Ngizokhokha malini uma ngenza inkokhelo ka-R5 000?",
    "Ngicela ubale izindleko zokudlulisa imali ku-akhawunti yami.",
    "Ngibone inkokhelo engingayazi ku-akhawunti yami futhi ngifuna ukuyiphikisa.",
    "Ngicela ubhalise isikhalazo ngenkokhelo engingayigunyazanga.",
    "Hlola ibhalansi ye-akhawunti yami usebenzisa imininingwane yami yekhasimende.",
    "Izobiza malini imali yokudlulisa u-R1 200?",
    "Ngifuna ukufaka isikhalazo mayelana nokuthengiselana engingakwazi."

    "Kan jy asseblief my huidige rekeningsaldo nagaan?",
    "Hoeveel geld is tans in my bankrekening beskikbaar?",
    "Bereken die transaksiefooi vir 'n oorplasing van R2 500.",
    "Hoeveel sal dit my kos om 'n betaling van R5 000 te maak?",
    "Bereken asseblief die koste om geld vanaf my rekening oor te plaas.",
    "Daar is 'n onbekende transaksie op my rekening wat ek wil betwis.",
    "Ek wil 'n klagte indien oor 'n betaling wat ek nie goedgekeur het nie.",
    "Kan jy my rekeningsaldo met behulp van my kliëntbesonderhede nagaan?",
    "Wat sal die bankfooi wees vir 'n oorplasing van R1 200?",
    "Ek wil 'n dispuut aanteken oor 'n transaksie wat ek nie herken nie."
]
)


class Router:
    def __init__(self):
        self.encoder = FastEmbedEncoder(name="BAAI/bge-small-en-v1.5")
        self.routes = [banking_queries, banking_actions]
        self.router = IndexedRouter(encoder=self.encoder, routes=self.routes)
        self.probability_calibrate()

    def probability_calibrate(self):
        self.X = [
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

        # Zulu Banking queries (6)
        "Yikuphi ukuvikelwa okunikezwa amakhasimende yiKhodi Yokusebenza Kwamabhange?",
        "Ungangichazela ukuthi i-CODI iyivikela kanjani imali yami?",
        "Yimiphi imiphumela yokwephula imithetho ye-FAIS?",
        "Yimaphi amalungelo enginawo lapho ngenza isivumelwano sokubolekwa kwemali?",
        "Ibhange lingabelana ngaphansi kwaziphi izimo ngemininingwane yami yomuntu siqu?",
        "Ngingalucela kanjani ngokusemthethweni ulwazi olugcinwe yibhange lami?",

        # Zulu Banking actions (6)
        "Ungangibheka ukuthi ingakanani imali esele ku-akhawunti yami?",
        "Kuzobiza malini ukudlulisa u-R3 500 kwenye i-akhawunti?",
        "Ngibone imali edonswe ku-akhawunti yami engingayazi futhi ngifuna ukuyibika.",
        "Ungakwazi ukubala imali ekhokhwayo ngokudlulisa u-R1 200?",
        "Ngicela uhlole ukuthi ingakanani imali etholakalayo ku-akhawunti yami.",
        "Ngifuna ukufaka isikhalazo ngokuthengiselana engingakugunyazanga.",

        # Zulu None (6)
        "Ungangichazela ukuthi ukufunda ngomshini kusebenza kanjani?",
        "Iliphi iqembu elawina iNdebe Yomhlaba Yombhoxo yakamuva?",
        "Ngibhalele umsebenzi wePython ohlela uhlu lwezinto.",
        "Liyini inhloko-dolobha yase-Australia?",
        "Ungangincoma amafilimu amahle ezinganekwane zesayensi?",
        "Isebenza kanjani inqubo ye-photosynthesis?", 

        # Afrikaans Banking queries (6)
        "Watter beskerming bied die Gedragskode vir Banke aan kliënte?",
        "Kan jy verduidelik hoe CODI my geld beskerm?",
        "Wat is die gevolge daarvan om FAIS-regulasies te oortree?",
        "Watter regte het ek wanneer ek 'n kredietooreenkoms aangaan?",
        "Onder watter omstandighede mag 'n bank my persoonlike inligting deel?",
        "Hoe versoek ek formeel toegang tot inligting wat my bank bewaar?",

        # Afrikaans Banking actions (6)
        "Kan jy nagaan hoeveel geld in my rekening oor is?",
        "Hoeveel sal dit kos om R3 500 na 'n ander rekening oor te plaas?",
        "Ek het 'n onbekende debiet op my rekening opgemerk en wil dit aanmeld.",
        "Kan jy die fooie vir 'n oorplasing van R1 200 bereken?",
        "Gaan asseblief na hoeveel geld in my rekening beskikbaar is.",
        "Ek wil formeel 'n dispuut aanmeld oor 'n transaksie wat ek nie gemagtig het nie.",

        # Afrikaans None (6)
        "Kan jy verduidelik hoe masjienleer werk?",
        "Wie het die mees onlangse Rugbywêreldbeker gewen?",
        "Skryf vir my 'n Python-funksie wat 'n lys sorteer.",
        "Wat is die hoofstad van Australië?",
        "Kan jy 'n paar goeie wetenskapfiksieflieks aanbeveel?",
        "Hoe werk fotosintese?"
    ]

        self.y = ['banking_queries'] * 6 + ['banking_actions'] * 6 + [None] * 6 + ['banking_queries'] * 6 + ['banking_actions'] * 6 + [None] * 6 + ['banking_queries'] * 6 + ['banking_actions'] * 6 + [None] * 5
        self.router.fit(X=self.X, y=self.y)

    def sem_router(self, user_prompt):
        return self.router(user_prompt)

semantic_router = Router()
semantic_router.probability_calibrate()
print(semantic_router.sem_router("What is my bank balance"))