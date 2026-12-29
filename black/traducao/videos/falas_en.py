"""Inglês das falas dos filmes do Innocent Black, na ordem da transcrição (voz_ja.json: {filme: [[início, fim, falante, japonês]]}).
Uso: python falas_en.py  -> grava passo2.json (o que `tools/videos.py black grava` lê)."""
import json
from pathlib import Path

D = Path(__file__).parent
EN = {
 "EVENT_001": ["“What's wrong? You look so serious.”", "“Mm…”", "“Jinguji always has that look on his face, doesn't he?”", "“Mr. Jinguji?”", "“Boss, I'll make some coffee.”",
   "“Women… I just don't get them.”", "“What? What happened? For you to say something like that…”", "“Right. And you think women are silly, simple creatures.”",
   "“That's not true. It really isn't.”", "“That woman…”"],
 "EVENT_002": ["“Hm? Th-that sound…”", "“You're finished.”", "“Kh… Don't think you'll get away with this!”", "“Everything said here has been recorded.”",
   "“Your crimes will soon be brought to light.”", "“Ugh… nngh…”"],
 "EVENT_003": ["“Don't stick your nose any further into this.”", "“If you value your life, back off.”", "I couldn't even turn around."],
 "EVENT_004": ["“Touko!”"],
 "EVENT_005": ["“Touko!”", "“Jinguji… you came for me…”", "“Touko…”", "“I… I messed up…”", "“Touko, I'll call an ambulance!”", "“It's too late for me…”",
   "“Stop it. Don't talk!”", "“I put you through so much… I'm sorry…”", "“Now I can… go to him…”", "“Thank you… for everything…”", "“Touko…”"],
 "EVENT_006": ["“Enami…”", "“I came for that evidence you mentioned.”", "“Hand it over.”", "“There's no such thing.”", "“I see.”", "“Don't hand it over, you die.”",
   "“My orders: kill you if you don't.”", "“Want to die?”", "“Stop it!”", "“What are you doing?”", "“Oh my god…”", "“Let go of him! Let him go, now!”", "“No.”",
   "“Youko, run! Save yourself, at least…”", "“Boss…”", "“You came here to take the evidence. Is that it?”", "“Then you're wasting your time. It isn't here.”", "“What?”",
   "“It's true. Search the whole room if you don't believe me. It really isn't here.”", "“But I'll bring it to you later, I promise. So please don't kill him!”", "“Youko…”",
   "“I can't trust that.”", "“Then take me with you as a hostage. That's enough, isn't it?”", "“Don't! That's crazy…”", "“Well?”", "“All right.”", "“We'll do that.”",
   "“Now let him go!”", "“Youko…”", "“Boss… I'll be all right.”", "“Bring the evidence to our office later.”", "“The IK Building, just past the Koma Theater.”",
   "“Let's go.”", "“Yes.”", "“Youko…”", "“How many times… have I put you in danger…”", "“Youko…”"],
 "EVENT_007": ["“Youko!”", "“Nn… ah…”", "“Where am I…”", "“Youko, are you all right?”", "“Boss…”"],
 "EVENT_008": ["“Li!”", "“So it's you.”", "“Did you kill him?”", "“Yes.”", "“That man is Wang Longjing, isn't he?”", "“That's right.”", "“Why did you kill him?”",
   "“That's none of your business.”", "“More to the point, how did you find this place?”", "“A woman named Reika told me.”", "“Rei… Lihua did…”",
   "“She asked me to give you a message, but I never got to.”", "“A message?”", "“I'll tell you, and only you.”", "“She said, ‘I never stopped looking for you.’”",
   "“Lihua… was looking for me…”", "“Do you know what it means?”", "“I think so.”", "“Thank you.”", "“Step outside.”", "“This place is too small for a fight.”"],
 "EVENT_009": ["“Will this do?”", "“It'll do.”", "“Did you manage to save that woman?”", "“Yes.”", "“Have you come to avenge someone?”", "“You think you can beat me?”",
   "“You seem sure of your skills, but they won't work on me.”", "“I'd guess not.”", "“Knowing that, why still fight?”", "“You have no chance of winning.”",
   "“Whatever happens, you won't back down… is that it?”"],
 "EVENT_010": ["“Li! Stop!”", "“Stop it!”", "“Stooop!”", "“Liii!”"],
 "EVENT_011": ["“Youko…”", "“Um… I…”", "“I came to get my things.”", "“I see.”", "“Boss…”", "“This is… for the best, isn't it?”", "“Boss…”", "“Goodbye.”",
   "“Snow…”", "“This is… for the best.”", "“Now it's…”"],
 "EVENT_013": ["“Don't stick your nose any further into this.”", "“The investigation's over.”", "“Damn it.”"],
 "EVENT_014": ["“Boxing, huh? Nice moves.”", "“What's wrong? Done already?”", "“Then I'm coming for you.”", "“Damn…”", "“Persistent bastard.”", "“Damn…”",
   "“You won't be able to breathe for a while. But I doubt you'll die.”", "“How… you shouldn't be able to breathe…”"],
 "EVENT_015": ["“Yes, hello?”", "“Imaizumi? It's Jinguji.”", "“Jinguji! Where are you right now?”", "“I looked for you. No one knew where you were.”",
   "“Sorry. I caused you trouble.”", "“Not at all.”", "“The police came here too, about Enami and Aizawa.”", "“I see.”", "“They asked where you were.”",
   "“They want you as a key witness and asked me where you are.”", "“Not that I'd tell them, even if I knew.”", "“I really am sorry. I've put you through a lot.”",
   "“What are you talking about? I don't remember any such thing.”", "“Snow.”", "“Huh?”", "“Oh, it's started falling.”", "“Imaizumi. Do you know where Enami lives?”",
   "“Yes. Of course I do, but…”", "“Tell me.”", "“I don't mind, but…”", "“Please.”"],
 "EVENT_016": ["“Cake, cake!”", "“No. Wait until Mister gets home.”", "“Nooo! I want chocolate cake now!”", "“Let's just eat it first!”", "“Nope. I didn't make it for you.”",
   "“Whaaat!”", "“Talk like that, and Mister might not come home anymore.”", "“He might go elsewhere.”", "“No! I really love Mister!”", "“Really?”", "“Yeah!”",
   "“That makes Mommy happy.”", "“Then when Kousuke gets home, the three of us will have chocolate cake.”", "“Yeah!”", "“Forgive me.”", "“I'll avenge you, whatever it takes…”"],
 "EVENT_018": ["“Youko?”", "“Youko isn't here?”", "“Dear Boss,”", "“I've gone shopping.”", "“I made you some sandwiches.”", "“Please have some.”",
   "“And please don't push yourself too hard.”", "“Youko.”"],
 "EVENT_019": ["“Dr. Abe! Dr. Abe!”", "“Are you in here?”", "“Dr. Abe?”", "“Doctor…”", "“What are you doing?”", "“What are you doing in my office!”",
   "“Um, Mr. Niiyama in 206 suddenly took a turn for the worse. I paged you, but…”", "“So you just walk into other people's rooms?”", "“I-I'm very sorry.”",
   "“That's as low as it gets. You thief!”", "“I'm sorry. I'll be careful from now on…”", "“I feel sick. Thanks to you.”",
   "“See to the patient yourself!”", "“B-but!”", "“Get out!”", "“But!”", "“I said get out!”", "“Doctor! Dr. Abe!”", "“Doctor, please! Treat the patient!”", "“Doctor!”"],
 "EVENT_020": ["“Don't stick your nose any further into this.”", "“If you value your life, back off.”"],
 "EVENT_021": ["“You again.”", "“You bastard…”", "“Takeda!”", "“Boss!”", "“Don't! Stay away from him!”", "“Let him go. The police are on the way.”", "“You can't get away now.”",
   "“Don't make things any worse.”", "“I have plenty of time to get away.”", "“Enough to kill everyone here first.”", "“Boss!”", "“If you're gonna kill, I'm enough for you.”",
   "“Quit toying with me and just get it over with!”", "“My orders are to make you suffer first.”", "“Boss!”", "“Damn… what do I do…”",
   "“If you're holding something for someone, it'll do you no good.”", "“Get rid of it.”", "“Wait!”", "“Go ahead, kill him.”", "“You people will be finished.”",
   "“What do you mean?”", "“I have what you were talking about yesterday.”", "“Key evidence on the Iwabe-gumi insurance murders.”", "“Kill him and I hand it to the police.”",
   "“Even if you kill me, I've made sure it reaches them.”", "“So don't waste your effort.”", "“But spare him, and I won't give it to the police.”", "“I promise you that.”",
   "“All right.”", "“Boss!”", "“Are you okay?!”", "“Damn…”", "“You're cut!”", "“You got off by a hair.”", "“I'll take you to a hospital right now! Just hang on!”"],
 "EVENT_022": ["“Touko…”", "“Touko!”", "“Gah…”"],
 "EVENT_024": ["“No… Please wait!”", "“Why?”", "“Why would you say that…”", "“You know why.”", "“How many times have you been in danger?”", "“It's because you're my assistant.”",
   "“If you weren't at my side, you'd never have to face danger.”", "“So… please understand.”", "“Understand what?!”", "“No.”", "“I don't want to quit!”", "“Please, Boss.”",
   "“Let me stay by your side!”", "“I want to be by your side!”", "“I don't care what happens to me!”", "“Boss…”", "“Whatever you say, I won't change my mind.”", "“Boss…”",
   "“If you won't quit on your own, I'll fire you.”", "“Fire… me?”", "“Was I in your way?”", "“Was I no help at all?”", "“Did you never need me?”", "“Boss! Answer me!”",
   "“I have never needed anyone. Not once.”", "“This is all I can do.”", "“If it keeps you safe… this is for the best.”"],
 "EVENT_025": ["“Took you long enough. Bastard!”", "“Quiet.”", "“If you don't want to die, answer my questions.”", "“You…”", "“Daaaah!”", "“Shouldn't have tried that.”",
   "“Looks like this one will do better.”", "“N-no, stop! I'll do anything, don't shoot!”", "“Where's the woman?”", "“She ain't here.”", "“Where is she?”", "“The, the second floor.”",
   "“Of this building?”", "“Yeah.”", "“You'd better not be lying.”", "“No…”", "“Hey, is that true?”", "“The guy dead in the toilet told me different.”",
   "“Won't you talk straight till you die too?”", "“N-no, stop! I'll tell the truth! So…!”", "“So the woman isn't on the second floor.”", "“N-no…”", "“Then where is she?”",
   "“Harumi. A warehouse at Harumi Pier.”", "“A warehouse?”", "“One the gang owns.”", "“Tell me exactly where.”",
   "“G-go straight down Harumi-dori, turn right just before the end, then take the second left.”", "“It says HK-6 on it, so…”", "“Warehouse HK-6, then.”", "“Yeah…”", "“Is the woman safe?”",
   "“I asked if she's safe!”", "“She should be, for now.”", "“For now?”", "“What does that mean? Answer me!”", "“She's going to be killed. The boss ordered Li to do it.”",
   "“Li's there?”", "“Yeah…”", "“Waah!”", "“I'm borrowing this.”"],
 "EVENT_026": ["“He's the one who… Touko…”", "“What's the matter? Going to hit me?”", "“Kh…”", "“Don't bother. It's useless.”", "“Boss, I'm back…”", "“Oh…”",
   "“Go over there!”", "“What…”", "“I hope we never meet again.”", "“Boss…”", "“The same thing again… just like then…”", "“Damn it!”", "“Boss…”",
   "“Are you all right? Did that man do anything to you?”", "“I'm fine.”", "“Really?”", "“Yeah.”", "“You can tell me, you know. Anything.”",
   "“If something was done to you, say so…”", "“If it hurts, say it hurts…”", "“Tell me, at least. Just me.”", "“How much better it would be if you did…”"],
 "EVENT_027": ["“Heh heh, you sucker. Walked right into the trap.”", "“I'll blow your brains out!”", "“Suit yourself.”", "“Wait! You never said you'd kill him!”",
   "“Shut up! Keep quiet!”", "“Huh…? It-it's not loaded!”", "“You tricked me!”", "“Shall we go?”", "“Ah, J-Jinguji…”", "“Worried about Yoshii?”", "“No…”"],
 "EVENT_028": ["“Wait!”"],
 "S03_066": ["“What?”", "“Aah, damn it…”", "“What a pain.”", "“Why am I the only one who gets stuck with this?”", "“Jeez.”", "“Let's see…”", "“Ah, this is it.”", "“Okay, that'll do.”"],
}

if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(D.parents[2] / "tools"))
    import videos
    JA = json.load(open(D / "voz_ja.json", encoding="utf-8")); out = {}; ruim = []
    for v, es in JA.items():
        if not es: continue
        assert len(EN.get(v, [])) == len(es), (v, len(es), len(EN.get(v, [])))
        L = []
        for i, ((a, b, quem, ja), en) in enumerate(zip(es, EN[v])):
            prox = es[i + 1][0] if i + 1 < len(es) else b + 4
            b = round(min(prox, max(b, a + max(1.0, len(en) / videos.CPS + 0.05))), 2)   # tempo para ler, sem invadir a próxima
            F = {videos.nome(x): x for x in videos.filmes("black")}
            h = videos.seq_header(videos.filme_bytes("black", F[v]))["h"]
            e = [a, b, quem, ja, en]
            if videos.confere(e, h): ruim.append((v, i, videos.confere(e, h), en))
            L.append(e)
        out[v] = L
    print(len(out), "filmes", sum(map(len, out.values())), "falas; fora do limite:", len(ruim))
    for r in ruim: print(*r)
    json.dump(out, open(D / "passo2.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
