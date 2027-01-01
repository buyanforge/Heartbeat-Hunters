"""English words of the website."""
TITLE = "Heartbeat Hunters, a mobile game about heroes and home"
ABOUT = "Build a cottage, fill it with heroes and fight beside them. A free-to-play game for Android in English and Russian, still in the making."
SKIP = "Skip to the page"
NAV_LABEL = "On this page"
NAV = [("home", "Home life"), ("heroes", "Heroes"), ("battles", "Battles"), ("questions", "Questions")]
FOOT_LABEL = "Help and rules"
FOOT = [("support", "Support"), ("privacy", "Privacy"), ("terms", "Terms")]
MADE_BY = 'Made in Australia by <a href="https://buyanforge.com/">Buyan Forge</a>. © 2026 Buyan Forge. All rights reserved.'

LEAD = "Build a cottage, fill it with heroes, and fight beside them."
FACTS = ["Free Android beta", "Android 8+", "No account needed to start"]
STATE = "In English and Russian. We are still making it, and it is not in any app store yet."
GET_IT = "Download for Android"
LANDS_LABEL = "Choose a home"
LANDS = [("Emberglass", "Cinder, Seraphine and Kael"), ("Tidepool", "Marina, Caspian and Nereus"), ("Mossglass", "Rowan, Pip and Sylva"),
         ("Snowpine", "Isolde, Sir Crumb and Leon"), ("Seabreeze", "Aeris, Finch and Zephyr"), ("Dunecamp", "Sirocco, Briar and Orion"),
         ("Sunspire", "Aurelia, Aurel and Lucien"), ("Moonvine", "Vesper, Nyx and Morrigan"), ("Faebloom", "Titania, Mallow and Florian")]
SCENE_ALT = "A cottage from the game with three heroes standing in front of it"
TO_DAY, TO_DUSK = "By day", "At dusk"

FIRST_H = "Your first minutes in the game"
FIRST = [("Choose a cottage", "There are nine, from a snowy pine house to a lighthouse by the sea.", "The game asks you to choose your first cottage and shows all nine"),
         ("Clear the pond", "The pond is overgrown and full of branches. Catch your first fish, and the water clears.", "The pond in the game with muddy water, branches and an old dark lantern"),
         ("Light the lantern", "Three taps wake the old stone lantern. It stays lit, and the water lilies come back.", "The same pond with clear water, water lilies and the lantern lit")]
CLIP_H = "The game in 20 seconds"
CLIP = ["Three taps light the old lantern.", "Seraphine and her friends win a fight that helps repair the pond.", "A friend visits a cottage and finds the lantern there as a keepsake."]
CLIP_PLAY, CLIP_ALT, CLIP_NOTE = "Play", "Seraphine fights beside Pip and the Keeper in a forest clearing", "No sound, {s} MB"
NEXT, AGAIN = "Next", "Back to the first"

HOME_H = "A home that fills up"
HOME_P = ["Add rooms, make furniture and invite heroes to stay. They warm up by the fire, read, cook and sit on your sofa.",
          "Go fishing at the pond and keep a book of what you catch. Friends can visit your cottage and leave a reaction."]
MEND_H = "Mend the village"
MEND_P = "A pond garden, a greenhouse and a festival courtyard have fallen apart. You and your heroes repair them step by step, over several days."
GARDEN = ["The pond garden before the repair, dry and broken", "Water is back and there is a small bridge", "Lanterns, water lilies and the frame of a pavilion", "The finished garden with a roofed pavilion"]

HEROES_H = "Your heroes write to you"
HEROES_P = "The game has 61 heroes, and each has five short stories. Read all five, and the hero sends you a letter with a picture. New heroes come through wishes, where chance decides who arrives."
LETTERS_LABEL = "Letters from nine heroes"

FIGHT_H = "Five of you against the trail"
FIGHT_P = ["Choose five fighters and decide where each one stands. There are nine classes, and each is strong against four others. Water beats fire, fire beats leaf, and leaf beats water.",
           "The Embertrail has 345 stages. Your team goes on fighting there while you are away. In the arena you meet the teams of other players, and bots that are marked as bots."]
BATTLE_ALT = "A battle in the game: five heroes fight a forest golem and dark knights on a woodland path"
TRAIL_ALT = "The Embertrail map in the game with the first four stages"

GET_H = "Get the game"
GET_P = "You download the game here and install it yourself, because it is not in an app store yet. There is no version for iPhone."
GET_LABEL, GET_INFO = "Download version {v}", "{s} MB, for Android 8 or newer"
GET_DIRECT = "The newest version, for Android 8 or newer"
NEWS = "What’s new"
QR = "On a computer? Point your phone’s camera here to open this page on it."
QR_ALT = "QR code that opens the download on heartbeathunters.com"
GET_NONE = "The download is not available at the moment. Please try again later."
GET_STEPS = [("Download the file", "Open this page on your Android phone and tap the button. Your browser may warn you about the file, as it does with apps from outside a store. Check that the address at the top is heartbeathunters.com, then keep the file."),
             ("Open it", "Tap the finished download. The first time, Android asks whether your browser may install apps. Allow it and go back."),
             ("Install", "Tap Install. If Play Protect offers to scan the app, let it. Afterwards you can take the permission away from your browser again.")]
GET_NOTES = ["<b>If you already have the game,</b> do not delete it. Install the new file over it, and your progress stays. The game also tells you about new versions and can install them itself.",
             "<b>If your phone refuses,</b> it may have a stricter setting. On many Samsung phones it is called Auto Blocker, under Settings, Security and privacy. It protects the whole phone, so decide for yourself whether to turn it off. In some countries, Android itself also limits apps from outside a store."]

ASK_H = "Questions"
ASK = [("Is the game finished?", "No. You can play it now, but we are still building and testing it, so things change often and something may not work."),
       ("Which phones will it run on?", "On Android phones with Android 8 or newer and a 64-bit processor, which almost all of them have."),
       ("Do I need an account?", "No. You can play without one, and join everything. Your progress is kept on our server too, but you can only get it back on another phone with an account."),
       ("How do I reach you?", "Write to {mail}. You can also read <a href=\"support.html\">how to delete an account</a>.")]

PAGES = {
    "support": {
        "title": "Support", "about": "How to reach the makers of Heartbeat Hunters and how to delete your account.",
        "lead": "Write to {mail}. English and Russian are both fine.",
        "body": [
            ("When something goes wrong", ["Tell us what happened and what you did just before. It helps to know your phone model and the version of the game, which stands at the bottom of Settings. A screenshot helps too.",
                                            "Never send us your password. We will not ask for it."]),
            ("When you forgot your password", ["Open the account page in the game and tap “Forgot password?”. We send a code to your email address, and you choose a new password."]),
            ("How to delete your data without an account", ["<ol><li>Open Settings in the game, then the account page.</li><li>Tap “Delete or start again” and choose “Delete my data”.</li><li>Read what happens, tick both boxes and confirm.</li></ol>",
                "Your progress is deleted from our server and from the phone at once, and we cannot bring it back."]),
            ("How to delete your account", ["<ol><li>Open Settings in the game and sign in to your account.</li><li>On the account page, tap “Delete or start again”.</li><li>Choose “Delete account” and follow the steps.</li></ol>",
                                             "The account closes at once and other players no longer see you. We keep a copy for 90 days in case you change your mind. To get it back, sign in with the same email and password and choose Restore. After 90 days it is erased.",
                                             "If you cannot open the game, or want everything erased sooner, write to {mail} from the email address of the account."]),
        ]},
    "privacy": {
        "title": "Privacy", "about": "What Heartbeat Hunters and this website learn about you, how long we keep it and how to have it deleted.",
        "lead": "This page says what we learn about you on this website and in the game, how long we keep it, and how to have it deleted.",
        "last": "Last changed on 1 January 2027.",
        "body": [
            ("Who we are", ["We are Buyan Forge. Behind that name is one person, Sergey Milovskiy, in New South Wales, Australia. We decide what happens to the information described here. Write to us at {mail}."]),
            ("On this website", ["This website sets no cookies and does not follow visitors. It is kept on computers of a company called GitHub. When you visit, GitHub writes down the number your device uses on the internet (the IP address) to keep the site safe. We cannot see that list. <a href=\"https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement\">Read what GitHub does with it</a>.",
                                 "The game file and the number of its newest version come from Cloudflare, which also sees your IP address when you open the front page.",
                                 "We count how often the front page is opened and how often the download button is pressed. For this, your browser sends an empty message through Cloudflare to our own server. The server keeps your IP address in its memory for half an hour, so that opening the page twice counts only once. It does not write the address down. We keep only the totals of each day, for two years."]),
            ("When you play without an account", ["Your progress is saved on your phone, and a copy is kept on our server. The game signs in to our server with a random key that it makes on your phone. We store only a scrambled form of that key, with your player number, your name in the game, your progress, what you do in the chat, with friends and in the arena, and which mail, gifts and codes you have used.",
                                                  "The game also sends a scrambled number of your phone, so that a chat mute, the daily arena limit and gifts that are given once still count after the game is installed again. We cannot turn it back into the real number of your phone, and we do not use it for anything else.",
                                                  "If you have no friends in the game and stay away for a year (90 days if you played on only one day), we delete this record and the copy of your progress. To delete it sooner, choose “Delete my data” in the game, or write to us with your player number. The note about gifts your phone has already received is deleted about 13 months after the last one."]),
            ("When you make an account", ["We store your email address, your password in a scrambled form that we cannot read, your name in the game, your friends and your progress. We use the email address for sign-in, for codes and for messages about your account."]),
            ("What other players see", ["Other players can see your name, player number, level, picture, best heroes and arena place. Friends can also visit a copy of your cottage and see your best fish. Nobody sees your email address."]),
            ("Chat", ["Everybody can read the public chat. Only you and your friend can read private messages in the game.",
                      "A program on our own server looks for insults and marks messages for us to check. We read a private message between players only when the program marks it or a player reports it. Another program on our server translates messages.",
                      "These messages are deleted after 14 days at the latest. Reports are deleted after 30 days.",
                      "If you write to us directly in the game, we read your messages. We keep the newest part of the conversation until your account is deleted. If you play without an account, we keep it for as long as you can write to us this way. After that, we delete it together with your player record. To have it deleted sooner, write to {mail} with your player number."]),
            ("How we count players", ["We count how many people play each day. For this, we note for each player when they were last online that day, which world they played in, whether they have an account and whether they are new.",
                                      "We normally delete these notes after about two days. If nobody plays for a while, they stay until the next time somebody does. After that, we keep only totals. Backup copies can hold the notes for up to 12 months.",
                                      "We also count how far new players get: how many start the game on a day, light the first lantern, finish an outing, and play again the next day or after a week. We work this out from the progress and the times that we already have, and note nothing more about you. It is the same with and without an account.",
                                      "We keep the totals for two years, and only we see them. They hold no names or player numbers. When very few people start on one day, a total can still be about one person."]),
            ("Your internet address", ["Our server uses your IP address to stop attacks, for example when somebody tries many passwords."]),
            ("Technical details from Unity", ["The game is made with Unity. Its software may send Unity technical details about your device, such as the model and the version of Android. The game has no advertising. <a href=\"https://unity.com/legal/game-player-and-app-user-privacy-policy\">Read what Unity does with it</a>."]),
            ("Photos", ["Photo mode saves pictures on your phone. They are not sent to us."]),
            ("Who helps us", ["<ul><li>Cloudflare passes the traffic between the game and our server, keeps our locked backup copies, and stores the game file that you download.</li><li>Resend delivers our emails with codes and messages about your account.</li><li>Microsoft runs the mailbox that you write to.</li><li>GitHub keeps this website.</li></ul>",
                               "Our game server is in Australia. These companies may also use computers in other countries. We do not sell what we know about you. We may have to show something to the police or a court if the law tells us to."]),
            ("How long we keep it", ["We keep your account until you delete it. After that we keep a copy for 90 days, so that you can change your mind, and then erase it. If you delete your data without an account, it is erased at once. Records of payments stay in our books. Backup copies can hold older data for up to 12 months before they are erased too.", "If an update makes your adventure in the game start over, we keep a copy of your earlier progress on our server for 90 days, so that we can bring it back if something goes wrong. After that it is deleted automatically. It is deleted at once when you delete your data or your account is erased."]),
            ("Why we are allowed to do this", ["We need most of this to give you the game you asked for. We look for attacks and insults to keep players safe. We count visits and players to see where the game needs to become better. We answer your letters because you wrote to us."]),
            ("Children", ["If you are under 18, please ask a parent or the adult who looks after you before you make an account or use the chat. A parent can ask us to delete a child’s account."]),
            ("What you can ask of us", ["You can ask what we know about you, and ask us to correct it, send you a copy or delete it. Write to {mail}. We answer within one month. You can also <a href=\"support.html\">delete your account yourself</a>.",
                                        "If our answer is not good enough, you can complain to the office that protects privacy in your country. In Australia, it is the <a href=\"https://www.oaic.gov.au/\">Office of the Australian Information Commissioner</a>."]),
            ("When this page changes", ["We put the new date at the bottom. If a change is important and you have an account, we tell you before it starts."]),
        ]},
    "terms": {
        "title": "Terms", "about": "The rules for playing Heartbeat Hunters and using this website.",
        "lead": "These are the rules for the game Heartbeat Hunters and for this website. If you do not agree with them, please do not use the game.",
        "last": "Last changed on 25 December 2026.",
        "body": [
            ("Who agrees to what", ["This is an agreement between you and Sergey Milovskiy, who works under the name Buyan Forge in Australia. In these rules, “we” means Buyan Forge."]),
            ("The game is still in the making", ["We test the game and change it often. Heroes, rules, numbers and pictures can change, and parts of the game can stop working for a while."]),
            ("What you may do", ["You may play the game for yourself, and share pictures and videos of it. You may not sell the game, change it and hand it on, or say that you made it."]),
            ("How to treat others", ["Do not insult, threaten or cheat other players. Do not send advertising. Do not write anything that breaks the law or shows other people’s private details. Do not use changed versions of the game or programs that play for you, and do not try to break into our server.",
                                     "Names and messages can be hidden or removed when they break these rules. You can report a message in the chat."]),
            ("Your account", ["Keep your password secret, and tell us if somebody else uses your account. You can <a href=\"support.html\">delete your account</a> whenever you want.",
                              "If you are under 18, please ask a parent or the adult who looks after you before you make an account or use the chat."]),
            ("Wishes", ["Wishes bring heroes by chance. We cannot promise that you will get a certain hero from a wish."]),
            ("What belongs to us", ["The name, pictures, stories and programs of the game belong to us, or to people who let us use them. If you think we used something of yours without asking, write to us.",
                                        "Except where the law allows it, you may not copy them, take them out of the game, or make another game or product with them."]),
            ("No training of AI", ["You may not collect the pictures, stories, texts, sounds or code of the game or of this website to train, test or improve an AI system, or have an AI system make copies of them, unless we agreed in writing first. We reserve these rights, also for text and data mining. Search engines may show this website in their results."]),
            ("When something does not work", ["We try hard, but we cannot promise that the game always works without a mistake or a break. The law gives you rights that nobody can take away, such as those under the Australian Consumer Law. Nothing in these rules changes them."]),
            ("When we can stop you", ["We can mute you, or close your account, if you seriously break these rules or break them again and again. We tell you why, unless the law does not let us. If you think we were wrong, write to us and we look at it again."]),
            ("When these rules change", ["We put the new date at the bottom. If a change is important and you have an account, we tell you before it starts."]),
            ("Which law applies", ["The law of New South Wales, Australia, applies. If you live somewhere else, the law that protects consumers in your own country still protects you."]),
            ("How to reach us", ["Write to {mail}."]),
        ]},
}
