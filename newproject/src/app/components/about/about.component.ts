import { Component, AfterViewInit } from '@angular/core';

@Component({
  selector: 'app-about',
  templateUrl: './about.component.html',
  styleUrls: ['./about.component.css']
})
export class AboutComponent implements AfterViewInit {

  ngAfterViewInit() {
    const counters = document.querySelectorAll('.count');
    const cards = document.querySelectorAll('.about-card');
    const speed = 200;

    const animateCount = () => {
      counters.forEach(counter => {
        const updateCount = () => {
          const target = +counter.getAttribute('data-target')!;
          const count = +counter.textContent!;
          const increment = target / speed;

          if (count < target) {
            counter.textContent = Math.ceil(count + increment).toString();
            setTimeout(updateCount, 20);
          } else {
            counter.textContent = target.toString();
          }
        };
        updateCount();
      });
    };

    // Observer to trigger both animations
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          // Show each card with delay for smooth stagger effect
          cards.forEach((card, i) => {
            setTimeout(() => card.classList.add('show'), i * 150);
          });

          // Start count animation
          animateCount();

          observer.disconnect();
        }
      });
    }, { threshold: 0.3 });

    const aboutSection = document.querySelector('.About-area');
    if (aboutSection) observer.observe(aboutSection);
  }
}
