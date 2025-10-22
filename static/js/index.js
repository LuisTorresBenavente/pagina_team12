document.addEventListener('DOMContentLoaded', () => {
  const track = document.querySelector('.carousel-track');
  const slides = Array.from(track.children);
  const carousel = document.getElementById('carousel');
  let currentIndex = 0;
  let autoSlide;

  function moveToSlide(index) {
    const slideWidth = slides[0].getBoundingClientRect().width;
    track.style.transform = `translateX(-${slideWidth * index}px)`;
  }

  function nextSlide() {
    currentIndex = (currentIndex + 1) % slides.length;
    moveToSlide(currentIndex);
  }

  function startAutoSlide() {
    autoSlide = setInterval(nextSlide, 3500); // Cambia cada 3.5 segundos
  }

  function stopAutoSlide() {
    clearInterval(autoSlide);
  }

  // Detener el carrusel al pasar el mouse
  carousel.addEventListener('mouseenter', stopAutoSlide);
  carousel.addEventListener('mouseleave', startAutoSlide);

  // Iniciar automáticamente
  startAutoSlide();
});
