import sys
sys.stdout.reconfigure(encoding='utf-8')

html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>❤️</title>

<style>

body{
    margin:0;
    background:#ffd6e7;
    font-family:'Segoe UI',cursive;
    display:flex;
    flex-direction:column;
    align-items:center;
}

/* PHOTO */
.photo{
    max-height:80vh;
    max-width:95vw;
    object-fit:contain;
    border-radius:14px;
    margin-top:20px;
}

/* BUTTON */
.open-btn{
    margin-top:25px;
    padding:14px 28px;
    font-size:20px;
    border:none;
    border-radius:40px;
    background:#ff4d88;
    color:white;
    cursor:pointer;
    box-shadow:0 6px 18px rgba(0,0,0,.25);
    transition:.25s;
}
.open-btn:hover{
    transform:scale(1.08);
    background:#ff2e7a;
}

/* MESSAGE CARD (hidden first) */
.card{
    display:none;
    margin-top:25px;
    margin-bottom:40px;
    background:rgba(255,255,255,.95);
    padding:25px 35px;
    border-radius:25px;
    backdrop-filter:blur(8px);
    box-shadow:0 8px 25px rgba(0,0,0,.25);
    max-width:480px;
    text-align:center;
}

h1{
    color:#ff2e7a;
}

p{
    font-size:20px;
    color:#222;
    line-height:1.6;
    min-height:140px;
}

/* HEARTS */
.hearts{
    position:fixed;
    inset:0;
    pointer-events:none;
}
.heart{
    position:absolute;
    color:#ff4d88;
    animation:float 10s linear infinite;
    opacity:.85;
}
@keyframes float{
    0%{transform:translateY(100vh) scale(.5);}
    100%{transform:translateY(-10vh) scale(1.2);}
}

</style>
</head>

<body>

<img src="photo.jpeg" class="photo">

<button class="open-btn" onclick="openLetter()">Click Me Beautiful</button>

<div class="card" id="card">
    <h1>Pillu ❤️</h1>
    <p id="message"></p>
</div>

<div class="hearts" id="hearts"></div>

<script>

/* typing text */
const text = `You are the best thing happened in my life
Lakshana, you are my peace, my happiness, my smile, my care
Thank you for being with me
Thank you for being such a glorious and amazing person

I love you forever 💕`;

function openLetter(){
    document.getElementById("card").style.display="block";
    typeWriter();
}

/* typing animation */
let i=0;
function typeWriter(){
    if(i<text.length){
        document.getElementById("message").innerHTML += text.charAt(i);
        i++;
        setTimeout(typeWriter,35);
    }
}

/* floating hearts */
const hearts=document.getElementById("hearts");
for(let i=0;i<40;i++){
 let h=document.createElement("div");
 h.className="heart";
 h.innerHTML="❤";
 h.style.left=Math.random()*100+"vw";
 h.style.fontSize=(15+Math.random()*30)+"px";
 h.style.animationDuration=(5+Math.random()*10)+"s";
 hearts.appendChild(h);
}

</script>

</body>
</html>
"""

with open("index.html","w",encoding="utf-8") as f:
    f.write(html_code)

print("Website created successfully! Open index.html ")