
const wrapper = document.getElementById('scrollWrapper');

// Scroll left/right by card width
function scrollByAmount(direction) {
  const scrollAmount = 320; // card width + gap
  wrapper.scrollBy({
    left: direction * scrollAmount,
    behavior: 'smooth'
  });
}

    const swiper = new Swiper('.swiper', {
      loop: true,
      autoplay: {
        delay: 4000,
        disableOnInteraction: false,
      },
      pagination: {
        el: '.swiper-pagination',
        clickable: true,
      }
    });

//counting numbers//
// Simple counter animation
const counters = document.querySelectorAll('.counter');

  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const counter = entry.target;
        const updateCount = () => {
          const target = +counter.getAttribute('data-target');
          const count = +counter.innerText;
          const increment = target / 100;

          if (count < target) {
            counter.innerText = Math.ceil(count + increment);
            setTimeout(updateCount, 30);
          } else {
            counter.innerText = target;
          }
        };
        updateCount();
        observer.unobserve(counter);
      }
    });
  }, { threshold: 1.0 });

  counters.forEach(counter => observer.observe(counter));


