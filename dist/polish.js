const isEnglish=document.documentElement.lang==='en';
function toggleTheme(){const next=document.documentElement.dataset.theme==='light'?'dark':'light';document.documentElement.dataset.theme=next;try{localStorage.setItem('next-theme',next)}catch{}paintThemeButton()}
function paintThemeButton(){const light=document.documentElement.dataset.theme==='light';document.querySelectorAll('.theme-toggle').forEach(b=>{b.setAttribute('aria-label',isEnglish?(light?'Switch to dark mode':'Switch to light mode'):(light?'الوضع الداكن':'الوضع الفاتح'));b.setAttribute('aria-pressed',String(light));b.innerHTML=light?'☾':'☀'})}
const header=document.querySelector('.app>header');header.querySelector('.row').innerHTML=`<a class="language-toggle" href="${isEnglish?'index.html':'en.html'}">${isEnglish?'العربية':'English'}</a><button class="secondary theme-toggle" onclick="toggleTheme()"></button>`;paintThemeButton();
const beforePolishRender=render;
render=function(){beforePolishRender();document.querySelectorAll('.muscle-target').forEach(el=>el.classList.add('target-panel'));};
// Toast feedback must remain visible inside the full-screen session dialog.
const beforeFocusToast=toast;toast=function(message){beforeFocusToast(message);if(focusOpen&&focusDialog.open){let status=focusDialog.querySelector('.focus-feedback');if(!status){status=document.createElement('div');status.className='focus-feedback';status.setAttribute('role','status');focusDialog.appendChild(status)}status.textContent=document.querySelector('#toast').textContent;setTimeout(()=>status.remove(),3500)}};
render();
