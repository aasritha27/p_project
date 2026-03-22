// =========================
// COPY TO CLIPBOARD + TOAST
// =========================
(function(){

    function copyText(text){
        if(navigator.clipboard && navigator.clipboard.writeText){
            return navigator.clipboard.writeText(text);
        }

        return new Promise(function(resolve, reject){
            var ta = document.createElement('textarea');
            ta.value = text;
            ta.style.position = 'fixed';
            ta.style.left = '-9999px';
            document.body.appendChild(ta);
            ta.select();

            try{
                document.execCommand('copy');
                resolve();
            } catch(e){
                reject(e);
            }

            document.body.removeChild(ta);
        });
    }

    function showToast(message){
        var t = document.createElement('div');
        t.className = 'toast';
        t.textContent = message;
        document.body.appendChild(t);

        requestAnimationFrame(function(){
            t.classList.add('show');
        });

        setTimeout(function(){
            t.classList.remove('show');
            setTimeout(function(){
                t.remove();
            }, 300);
        }, 3000);
    }

    function initCopy(){

        document.addEventListener('click', function(e){

            var btn = e.target.closest('.copy-btn');
            if(!btn) return;

            e.preventDefault();

            var text = btn.getAttribute('data-copy');
            var label = btn.getAttribute('data-label') || 'Copied';

            if(!text){
                showToast('Nothing to copy');
                return;
            }

            copyText(text).then(function(){
                showToast(label + ': ' + text);

                btn.classList.add('copied');

                setTimeout(function(){
                    btn.classList.remove('copied');
                }, 900);

            }).catch(function(){
                showToast('Copy failed');
            });

        });

    }

    if(document.readyState === 'loading'){
        document.addEventListener('DOMContentLoaded', initCopy);
    } else {
        initCopy();
    }

})();


// =========================
// SLIDESHOW AUTO MOVE
// =========================

let slides = document.querySelectorAll('.slide');
let index = 0;

function showSlides(){

    slides.forEach(slide => {
        slide.classList.remove('active');
    });

    index++;

    if(index > slides.length){
        index = 1;
    }

    slides[index - 1].classList.add('active');

    setTimeout(showSlides, 3000);
}

showSlides();