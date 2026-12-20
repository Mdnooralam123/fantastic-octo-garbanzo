# =====================================================================
#   SORRY APP  -  SAB SETTINGS YAHIN (sirf ye ek file badalni hai)
# =====================================================================

# ---------- 1) GEMINI API KEY ----------
# Key yahan daalo ya Vercel/Termux me env variable GEMINI_API_KEY set karo.
# DHYAN: key yahan likhi to is folder ko PUBLIC GitHub pe mat daalna (private repo ya vercel CLI use karo).
GEMINI_API_KEY = ""

# ---------- 2) AWAAZ (Gemini TTS) ----------
# Models ka order: pehla chalega, fail ho to agla (apne aap fallback).
#  - gemini-3.8-flash-tts       : sabse best, Odia support (docs me confirmed)
#  - gemini-3.8-flash-lite-tts  : tez + sasta, Odia support (docs me confirmed)
#  - gemini-3.1-flash-tts-preview : purana (Google ne Nov 2026 me band kar diya, isliye bas backup)
#  - gemini-2.5-flash-preview-tts : purana backup (Odia ka support docs me nahi hai)
# "3.5" naam ka koi Gemini TTS model abhi exist nahi karta. Kal ko naya aaye to bas naam list me jod do.
TTS_MODELS = [
    "gemini-3.8-flash-tts",
    "gemini-3.8-flash-lite-tts",
    "gemini-3.1-flash-tts-preview",
    "gemini-2.5-flash-preview-tts",
]
TTS_MODEL = "auto"          # "auto" = upar ke order me; ya koi ek naam. (Studio se bhi save hota hai)
TTS_VOICE = "Vindemiatrix"  # default awaaz (Studio me "Save" karoge to wahi permanent ho jayegi)

# Awaaz ka andaaz (pyaar se, dheere)
TTS_STYLE = "speaking slowly, softly and lovingly, warm and heartfelt, like gently apologising to someone dearly loved"
TTS_STYLE_LEGACY = "Say this in Odia, slowly, softly, lovingly and heartfelt, like gently apologising to someone dearly loved"
PAUSE_TAGS = True           # Odia line ke beech halka pause (3.8 models)

# ---------- 3) STUDIO + PERMANENT SAVE ----------
STUDIO_PASSWORD = "sorry123"   # /studio me "Save" aur "Models test" ke liye. BADAL DENA!
# Voice/model ko permanent save karne ka tarika (koi ek):
#  a) Vercel: Storage -> Upstash Redis (KV) jodo. Env apne aap lag jate hain (KV_REST_API_URL/TOKEN). Ya yahan daalo:
KV_URL = ""
KV_TOKEN = ""
#  b) Termux / apna server: file me save hota hai (kuch karna nahi).
SAVE_FILE = ""              # khali = saved.json isi folder me

# ---------- 4) NAAM + LINK ----------
HER_NAME = "Jaan"           # link me ?name=Priya se bhi badal sakta hai
YOUR_NAME = "Tumhara apna"  # link me ?from=Rahul se bhi badal sakta hai
WHATSAPP = ""               # e.g. "919876543210" (khali = button nahi dikhega)
PS = "P.S. Aaj chai ya coffee meri taraf se? ☕"

# ---------- 5) TEXT ----------
# Screen pe Hinglish dikhta hai; AWAAZ SIRF ODIA me bolti hai (neeche "_OD" / "od" wali lines).
APOLOGY_HI = (
    "Sabse pehle, thank you ki tumne ye khola. "
    "Mujhe pata hai meri wajah se tumhara din, tumhara mood aur shayad tumhara bharosa bhi hil gaya. "
    "Mujhe iska sach me bahut afsos hai. Main koi bahana nahi dunga. Galti meri thi, aur poori meri thi. "
    "Tumhari khamoshi mujhe tumhare gusse se zyada chubhti hai. Tum meri sabse pyaari ho. "
    "Mote kshama karidia. Bas ek mauka do, main tumhari muskaan wapas laa dunga."
)
APOLOGY_OD = (
    "ପ୍ରଥମେ, ଏହାକୁ ଖୋଲିଥିବାରୁ ଧନ୍ୟବାଦ। ମୁଁ ଜାଣେ ମୋ ଯୋଗୁଁ ତୁମର ଦିନ, ତୁମର ମନ, ଆଉ ହୁଏତ ତୁମର ଭରସା ବି ଆଘାତ ପାଇଛି। "
    "ମୋତେ ବହୁତ ଅନୁତାପ ହେଉଛି। ମୁଁ କୌଣସି ବାହାନା ଦେବି ନାହିଁ। ଭୁଲ ମୋର ଥିଲା, ପୂରା ମୋର। "
    "ତୁମର ଚୁପ୍ ରହିବା ମୋତେ ତୁମ ରାଗଠାରୁ ଅଧିକ କଷ୍ଟ ଦିଏ। ତୁମେ ମୋର ସବୁଠୁ ପ୍ରିୟ। "
    "ମୋତେ କ୍ଷମା କରିଦିଅ। ମୋତେ ଆଉ ଥରେ ସୁଯୋଗ ଦିଅ, ମୁଁ ତୁମର ହସ ଫେରାଇ ଆଣିବି।"
)

# Har step ki awaaz (ODIA). Step khatam hote hi agla step apne aap khulta hai.
# Index: 0 shuruaat | 1 maafi | 2 galtiyan | 3 mera haal | 4 shayari(auto) | 5 sorry | 6 waade | 7 aakhri sawaal
STEP_VOICE = [
    "ଶୁଣ। ମୋର ତୁମକୁ କିଛି କହିବାର ଅଛି। ଖାଲି ଥରେ, ପୂରା ଶୁଣିବ।",
    APOLOGY_OD,
    "ମୁଁ ତୁମକୁ ସମୟ ଦେଲି ନାହିଁ। ରାଗରେ ଖରାପ କଥା କହିଲି। ଆଉ ତୁମ ଭାବନାକୁ ହାଲୁକା ଭାବିଲି। ଏ ତିନୋଟି ମୋର ଭୁଲ, ଆଉ ମୁଁ ମନରୁ ମାନୁଛି।",
    "ତୁମେ ରାଗିଥିବା ଦିନରୁ ମୋର ହାଲ ବହୁତ ଖରାପ। ନିଦ ଆସୁନି, ଶାନ୍ତି ନାହିଁ। କେବଳ ତୁମ କଥା ମନେ ପଡ଼ୁଛି।",
    None,   # shayari step: saari shayari (neeche SHAYARI ki "od") apne aap bolti hai
    "ସରି। ସରି। ସରି। ମୋତେ କ୍ଷମା କରିଦିଅ। ମାଫ୍ କରିଦିଅ। ଏକ ହଜାର ଥର ସରି। ତୁମେ ଯେତେଥର କହିବ, ମୁଁ ସେତେଥର କହିବି।",
    "ମୋର ପ୍ରତିଜ୍ଞା। ରାଗରେ କହିବା ପୂର୍ବରୁ ଟିକିଏ ଅଟକି ଭାବିବି। ତୁମ କଥା ପୂରା ଶୁଣିବି। ପ୍ରତିଦିନ ତୁମ ପାଇଁ ସମୟ ବାହାର କରିବି। ଆଉ ତୁମକୁ କେବେ ଏକୁଟିଆ ଲାଗିବାକୁ ଦେବି ନାହିଁ।",
    "ତୁମେ ମୋତେ କ୍ଷମା କରିବ କି? ଖାଲି ଆଉ ଏକ ସୁଯୋଗ ଦିଅ।",
]
THANKS_OD = "ଧନ୍ୟବାଦ ମୋ ପ୍ରିୟ। ତୁମେ ମୋତେ କ୍ଷମା କଲ, ଏହା ମୋ ପାଇଁ ସବୁଠୁ ବଡ଼ ଉପହାର। ମୁଁ ପ୍ରତିଜ୍ଞା କରୁଛି, ଆଉ କେବେ ତୁମର ହସ କମିବାକୁ ଦେବି ନାହିଁ।"
PREVIEW_OD = "ମୋତେ କ୍ଷମା କରିଦିଅ, ମୋ ପ୍ରିୟ। ମୁଁ ତୁମକୁ ବହୁତ ଭଲ ପାଏ।"

# Apni ASLI galtiyan likho (Hinglish me dikhengi). Step 2 ki Odia awaaz (STEP_VOICE[2]) bhi usi hisaab se badlo.
MISTAKES = [
    ["Maine tumhe time nahi diya", "Tumhe meri sabse zyada zarurat thi aur main apni duniya me busy tha. Tumhari baat sunna meri priority honi chahiye thi."],
    ["Maine gusse me galat bola", "Jo lafz maine bole, wo tumhare layak nahi the. Gussa meri kamzori thi, aur uski saza tumne bhugti."],
    ["Maine tumhari feelings halki li", "Jo cheez tumhare liye badi thi, mujhe chhoti lagi. Ye meri samajh ki kami thi, tumhari over-thinking nahi."],
]
STATS = [["1000+", "baar dil me sorry bola"], ["0", "raaton ki poori neend"], ["∞", "tumhari yaad"]]
PROMISES = [
    "Gusse me bolne se pehle ruk kar sochunga.",
    "Tumhari baat poori sunke jawab dunga.",
    "Roz thoda time sirf tumhare liye rakhunga.",
    "Tumhe kabhi ye feel nahi hone dunga ki tum akeli ho.",
]
# en = Hinglish (screen pe) | od = Odia (screen pe BHI aur AWAAZ me bhi)
# Odia lines meri best koshish hain - kisi Odia bolne wale se ek baar zarur check karwa lena.
SHAYARI = [
    {"en": "Saza jo bhi ho manzoor hai, sar aankhon par,\nBas teri ye khamoshi mujhse sahi nahi jaati.",
     "od": "ଯେତେ ଦଣ୍ଡ ଦେବ ମୁଁ ମାନିବି, ମୁଣ୍ଡ ପାତି,\nତୁମର ଚୁପ୍ ରହିବା ମୋତେ ସହିହେଉନି ଆଉ।"},
    {"en": "Roothne ka haq tumhara, manana farz hai mera,\nBas itna keh do, ab bhi mujhse pyaar hai.",
     "od": "ରୁଷିବା ତୁମର ଅଧିକାର, ମନେଇବା ମୋର କର୍ତ୍ତବ୍ୟ,\nଖାଲି କୁହ, ଏବେ ବି ମୋତେ ଭଲ ପାଉଛ।"},
    {"en": "Tere bina chaand bhi benoor lagta hai,\nTu hans de to har gham door lagta hai.",
     "od": "ତୁମ ହସ ବିନା ଜହ୍ନ ବି ଫିକା ଲାଗେ,\nଥରେ ହସିଦିଅ, ମୋ ସବୁ ଦୁଃଖ ଦୂର ହେବ।"},
    {"en": "Meri har dua mein, meri har subah mein tumhi ho,\nKhafa bhi ho jao, to meri wajah tumhi ho.",
     "od": "ମୋ ପ୍ରତି ପ୍ରାର୍ଥନାରେ, ମୋ ପ୍ରତି ସକାଳରେ ତୁମେ,\nରାଗିଲେ ବି ମୋ ବଞ୍ଚିବାର କାରଣ ତୁମେ।"},
    {"en": "Ek maafi mein sab kuch kehna mushkil hai,\nPar tujhse door rehna usse bhi mushkil hai.",
     "od": "ଗୋଟିଏ କ୍ଷମାରେ ସବୁ କହିହେବ ନାହିଁ,\nତୁମଠାରୁ ଦୂରରେ ରହିବା ତା'ଠୁ ବି କଷ୍ଟ।"},
    {"en": "Tu naraaz hai to dil mera beqaraar hai,\nEk muskaan de de, mujhe tera intezaar hai.",
     "od": "ତୁମେ ରାଗିଲେ ମୋ ମନ ଅସ୍ଥିର ହୁଏ,\nଥରେ ହସିଦିଅ, ମୁଁ ତୁମ ଅପେକ୍ଷାରେ ଅଛି।"},
    {"en": "Maaf kar de ae meri jaan, bas itni si iltija hai,\nTere bina meri har khushi bhi ek saza hai.",
     "od": "କ୍ଷମା କରିଦିଅ ମୋ ପ୍ରିୟ, ଏତିକି ମୋର ମିନତି,\nତୁମ ବିନା ମୋର ସବୁ ଖୁସି ଏକ ଦଣ୍ଡ।"},
]

# Gemini ki prebuilt voices (naam, style)
VOICES = [
    ["Vindemiatrix","Gentle"],["Achernar","Soft"],["Sulafat","Warm"],["Algieba","Smooth"],["Enceladus","Breathy"],
    ["Charon","Informative"],["Gacrux","Mature"],["Schedar","Even"],["Iapetus","Clear"],["Erinome","Clear"],
    ["Despina","Smooth"],["Achird","Friendly"],["Zubenelgenubi","Casual"],["Umbriel","Easy-going"],["Callirrhoe","Easy-going"],
    ["Aoede","Breezy"],["Kore","Firm"],["Orus","Firm"],["Alnilam","Firm"],["Rasalgethi","Informative"],
    ["Sadaltager","Knowledgeable"],["Algenib","Gravelly"],["Pulcherrima","Forward"],["Zephyr","Bright"],["Autonoe","Bright"],
    ["Puck","Upbeat"],["Laomedeia","Upbeat"],["Sadachbia","Lively"],["Leda","Youthful"],["Fenrir","Excitable"],
]
