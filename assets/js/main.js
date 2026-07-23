document.addEventListener('DOMContentLoaded', function () {
    document.addEventListener('keyup', function (e) {
        if (e.key === 'Escape') {
            document.body.classList.remove('mobile-menu');
        }
    });

    document.querySelectorAll('.menu_opener').forEach(function (opener) {
        opener.addEventListener('click', function (e) {
            e.preventDefault();
            document.documentElement.classList.toggle('menu-open');
        });
    });

    document.querySelectorAll('.block-3-section-new').forEach(function (section) {
        const sliderContainer = section.querySelector('.block3Slider');
        const nextBtn = section.querySelector('.swiper-button-next');
        const prevBtn = section.querySelector('.swiper-button-prev');

        new Swiper(sliderContainer, {
            spaceBetween: 40,
            slidesPerView: 1,
            autoHeight: true,
            navigation: {
                nextEl: nextBtn,
                prevEl: prevBtn,
            },
        });
    });
});
