SORRY APP  -  Odia awaaz (Gemini live) + auto start + auto next + Hinglish UI
===========================================================================

SAB SETTINGS EK HI FILE ME:  settings.py
  (API key, models, voice, password, naam, maafi, galtiyan, shayari, waade - sab)

FILES
  app.py         server (Gemini TTS + pages)      page.html    main design
  settings.py    <<< YAHI BADALNI HAI              studio.html  voice chunne wala Studio (/studio)
  requirements.txt, vercel.json

------------------------------------------------------------------
A) TERMUX / LAPTOP PE CHALANA (sabse aasaan)
------------------------------------------------------------------
  pip install flask
  settings.py kholo -> GEMINI_API_KEY = "tumhari key"   (aistudio.google.com se)
  python app.py
  Browser: http://localhost:5000/studio   (voice chuno, preview suno, SAVE)
  Voice save hote hi saved.json me permanent ho jati hai (restart ke baad bhi).

------------------------------------------------------------------
B) VERCEL PE DEPLOY
------------------------------------------------------------------
  1. Is folder ko PRIVATE GitHub repo me daalo (ya `vercel` CLI se seedha deploy).
     DHYAN: settings.py me key likhi hai to repo PUBLIC mat rakhna.
     Behtar: settings.py me key khali chhodo aur Vercel -> Settings -> Environment Variables:
       GEMINI_API_KEY = <key>        STUDIO_PASSWORD = <apna password>
  2. Permanent voice save ke liye (Vercel me file save nahi hoti):
       Vercel -> Storage -> Create -> Upstash Redis (KV) -> Connect to project -> Redeploy.
     (env apne aap lag jate hain). Isse bina redeploy ke voice permanent badal sakte ho.
     Agar KV nahi jodna: settings.py me TTS_VOICE = "Charon" likh ke redeploy karo.
  3. Check:  https://tera-app.vercel.app/health   ->  "gemini_key": true

------------------------------------------------------------------
STUDIO  (/studio)
------------------------------------------------------------------
  - awaaz chuno + "Odia preview suno"
  - "Permanent save"  -> wahi awaaz + model sab links ke liye save (password chahiye)
  - "Saare models test karo" -> 3.8 / 3.8-lite / 3.1 / 2.5 me se kaun chal raha hai dikhata hai
  - Naam daal ke link banao -> WhatsApp pe bhejo

AUTO START / AUTO NEXT
  Link khulte hi envelope apne aap khulta hai, awaaz shuru ho jati hai, har step ki awaaz khatam
  hote hi agla step khulta hai. Upar "auto" button se manual kar sakte ho.
  Browser rule: kuch browsers (iPhone/Android Chrome/WhatsApp ka browser) bina ek tap ke awaaz
  allow nahi karte. Aisa ho to screen par likha aata hai "awaaz ke liye kahin bhi tap karo" -
  bas ek tap (kahin bhi), phir sab apne aap.

MODELS (settings.py -> TTS_MODELS, order me, fail ho to agla)
  gemini-3.8-flash-tts       best, Odia support (Google docs me confirmed)
  gemini-3.8-flash-lite-tts  tez/sasta, Odia support (confirmed)
  gemini-3.1-flash-tts-preview   purana - Google ne Nov 17 2026 ko band kar diya (sirf backup)
  gemini-2.5-flash-preview-tts   purana backup (Odia docs me listed nahi)
  "3.5" naam ka koi TTS model abhi nahi hai. Naya aaye to naam list me jod do.

SABSE ZARURI
  1. settings.py me MISTAKES aur STEP_VOICE[2] ko apni ASLI galti se badlo.
  2. Odia lines (APOLOGY_OD, STEP_VOICE, SHAYARI "od") meri best koshish hain -
     kisi Odia bolne wale se ek baar check karwa lo aur settings.py me sudhar do.
  3. STUDIO_PASSWORD badal do.
