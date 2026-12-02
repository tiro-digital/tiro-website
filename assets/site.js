/* footer logo: build once when visible, then idle shine; hover the logo to rebuild */
(function(){var f=document.querySelector('.fm');if(!f)return;
function play(){f.classList.remove('play','idle');void f.offsetWidth;f.classList.add('play');setTimeout(function(){f.classList.add('idle')},1700)}
if(!('IntersectionObserver' in window)){play();return}
var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){play();io.disconnect()}},{threshold:.6});io.observe(f);
var last=0;f.addEventListener('mouseenter',function(){var n=Date.now();if(f.classList.contains('idle')&&n-last>2500){last=n;play()}});})();
