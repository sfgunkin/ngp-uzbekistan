$(document).ready(function () {


    $(document).keyup(function (e) {
        if (e.key === 'Escape') {
            $('body').removeClass('mobile-menu');
        }
    });
});
document.addEventListener('DOMContentLoaded', function() {

    const block3Sections = document.querySelectorAll('.block-3-section');

    block3Sections.forEach(section => {
        const sliderContainer = section.querySelector('.block3Slider');
        const nextBtn = section.querySelector('.swiper-button-next');
        const prevBtn = section.querySelector('.swiper-button-prev');

        new Swiper(sliderContainer, {
            spaceBetween: 20,
            slidesPerView: 1,
            autoHeight: true,
            breakpoints: {
                320: {
                    slidesPerView: 1,
                    spaceBetween: 20
                }
            },
            navigation: {
                nextEl: nextBtn,
                prevEl: prevBtn,
            },
        });
    });

    const block3newSections = document.querySelectorAll('.block-3-section-new');

    block3newSections.forEach(section => {
        const sliderContainer = section.querySelector('.block3Slider');
        const nextBtn = section.querySelector('.swiper-button-next');
        const prevBtn = section.querySelector('.swiper-button-prev');

        new Swiper(sliderContainer, {
            spaceBetween: 40,
            slidesPerView: 1,
            autoHeight: true,
            loop: true,
            breakpoints: {
                320: {
                    slidesPerView: 1,
                    spaceBetween: 40
                }
            },
            navigation: {
                nextEl: nextBtn,
                prevEl: prevBtn,
            },
        });
    });


});

document.addEventListener('DOMContentLoaded', function () {

    let lastScrollTop = 0;
    const navbar = $('header');
    const scrollThreshold = 120;

    $(window).on('scroll', () => requestAnimationFrame(hasScrolled));

    function hasScrolled() {
        const st = $(window).scrollTop();

        if (st <= scrollThreshold) {
            navbar.removeClass('nav-up nav-down');
        } else if (st > lastScrollTop) {
            navbar.removeClass('nav-up').addClass('nav-down');
        } else {
            navbar.removeClass('nav-down').addClass('nav-up');
        }

        lastScrollTop = st;
    }
});



jQuery(function ($) {
    const $faq = $('.faq__wrap');
    if (!$faq.length) return;
    $faq.find('.faq__body').hide();
    $faq.find('.faq_head.active').each(function () {
        $(this).closest('.faq__item').find('.faq__body').show();
    });
    $faq.on('click', '.faq_head', function (e) {
        e.preventDefault();
        const $head = $(this);
        const $item = $head.closest('.faq__item');
        const $body = $item.find('.faq__body');
        if ($head.hasClass('active')) {
            $head.removeClass('active');
            $body.stop(true, true).slideUp(250);
            return;
        }
        $faq.find('.faq_head.active').removeClass('active');
        $faq.find('.faq__body:visible').stop(true, true).slideUp(250);
        $head.addClass('active');
        $body.stop(true, true).slideDown(250);
    });

});

document.querySelectorAll('.note-wrapper').forEach(wrapper => {
    const icon = wrapper.querySelector('.list-note-icon');

    // Відкриття/Закриття по кліку (для мобільних)
    icon.addEventListener('click', (e) => {
        e.stopPropagation();
        wrapper.classList.toggle('active');
    });

    // Закриття при кліку в будь-якому іншому місці
    document.addEventListener('click', (e) => {
        if (!wrapper.contains(e.target)) {
            wrapper.classList.remove('active');
        }
    });
});

jQuery(function ($) {

    $('.show_banks').on('click', function (e) {
        e.preventDefault();
        const $btn = $('.banks_wrap');
        const $wrap = $btn.closest('.how_to_apply_step');
        const $banks = $wrap.find('.banks');
        $banks.stop(true, true).slideToggle(250);
        $btn.toggleClass('active');
    });

});



$('.menu_opener').on('click', function (e) {
    e.preventDefault();
    $('html').toggleClass('menu-open');
});





