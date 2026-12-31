/* Easter egg for a .member-photo that has data-next-photo:
   10 clicks within 30 seconds swap the photo, and 5 more inflate it until it
   bursts out over the whole page. A click or Esc closes it.
   Nothing is stored, so a refresh restores the original photo. */
(() => {
    const clicksToSwap = 10;
    const swapWindowMs = 30000;
    const clicksToBurst = 5;
    const deflateAfterMs = 2500;
    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

    const photos = document.querySelectorAll('.member-photo[data-next-photo]');
    if (!photos.length) return;

    const style = document.createElement('style');
    style.textContent = `
        .photo-burst {
            position: fixed; inset: 0; box-sizing: border-box;
            width: 100%; height: 100%; max-width: none; max-height: none;
            margin: 0; padding: 0; border: 0; outline: 0; overflow: hidden;
            background: #ffd21f; cursor: zoom-out; user-select: none;
        }
        .photo-burst::backdrop { background: transparent; }
        .photo-burst-rays {
            position: absolute; left: 50%; top: 50%;
            width: 200vmax; height: 200vmax; margin: -100vmax 0 0 -100vmax;
            background: repeating-conic-gradient(#ffd21f 0 10deg, #ff9f1a 10deg 20deg);
        }
        .photo-burst img {
            position: absolute; inset: 0; margin: auto;
            width: min(100vw, 80vh); height: auto; aspect-ratio: 4 / 5; object-fit: cover;
        }
        .photo-burst-word {
            position: absolute; left: 4%; top: 3%;
            color: #fff; -webkit-text-stroke: .07em #111; paint-order: stroke fill;
            font: 900 clamp(60px, 11vw, 170px)/1 "Malgun Gothic", "Apple SD Gothic Neo", sans-serif;
            transform: rotate(-10deg);
        }`;
    document.head.append(style);

    photos.forEach(photo => {
        const wrap = photo.parentElement;
        const card = photo.closest('.member-card');
        let clicks = [];
        let next = null;
        let stage = 'original'; /* original -> swapping -> swapped -> burst */
        let puffs = 0;
        let deflateTimer = 0;

        photo.style.touchAction = 'manipulation'; /* no double-tap zoom on phones */
        photo.addEventListener('mousedown', event => {
            if (event.detail > 1) event.preventDefault(); /* no text selection */
        });

        photo.addEventListener('click', event => {
            if (stage === 'original') countForSwap(event.timeStamp);
            else if (stage === 'swapped') puff();
        });

        async function countForSwap(time) {
            if (!next) {
                next = new Image();
                next.src = photo.dataset.nextPhoto;
            }
            clicks = [...clicks, time].slice(-clicksToSwap);
            if (clicks.length < clicksToSwap || time - clicks[0] > swapWindowMs) return;

            clicks = [];
            stage = 'swapping';
            try {
                await next.decode();
            } catch {
                next = null; /* keep the original photo; clicking again retries */
                stage = 'original';
                return;
            }
            photo.src = next.src;
            stage = 'swapped';
            if (!reducedMotion.matches) {
                photo.animate([{ opacity: 0 }, {}], { duration: 600, easing: 'ease-out' });
            }
        }

        /* Each click pumps the photo up a little, like a balloon. */
        const scaleAt = n => 1 + 0.14 * n;
        const pose = (n, extra = 0) =>
            `scale(${scaleAt(n) + extra}) rotate(${n ? (n % 2 ? -1 : 1) * 2.5 * n : 0}deg)`;

        function puff() {
            clearTimeout(deflateTimer);
            if (puffs === clicksToBurst - 1) {
                burst();
                return;
            }
            const before = pose(puffs);
            puffs += 1;
            card.style.overflow = wrap.style.overflow = 'visible';
            card.style.position = 'relative';
            card.style.zIndex = 10;
            /* Grow towards the middle of the page and never cause sideways scrolling. */
            const box = card.getBoundingClientRect();
            const middle = (box.left + box.width / 2) / document.documentElement.clientWidth;
            photo.style.transformOrigin = `${Math.round(middle * 100)}% 50%`;
            document.documentElement.style.overflowX = 'hidden';
            document.body.style.overflowX = 'clip'; /* phones widen the page without this */
            photo.style.transform = pose(puffs);
            if (!reducedMotion.matches) {
                photo.animate([
                    { transform: before },
                    { transform: pose(puffs, 0.16), offset: 0.35 },
                    { transform: pose(puffs, -0.08), offset: 0.6 },
                    { transform: pose(puffs, 0.04), offset: 0.8 },
                    { transform: pose(puffs) }
                ], { duration: 420, easing: 'ease-out' });
            }
            deflateTimer = setTimeout(deflate, deflateAfterMs);
        }

        function restoreCard() {
            puffs = 0;
            photo.style.transform = '';
            photo.style.transformOrigin = '';
            photo.style.visibility = '';
            document.documentElement.style.overflowX = document.body.style.overflowX = '';
            card.style.overflow = wrap.style.overflow = '';
            card.style.position = card.style.zIndex = '';
        }

        async function deflate() {
            const from = pose(puffs);
            puffs = 0;
            photo.style.transform = '';
            if (!reducedMotion.matches) {
                await photo.animate([{ transform: from }, { transform: pose(0) }],
                    { duration: 500, easing: 'ease-in-out' }).finished;
            }
            if (puffs === 0 && stage === 'swapped') restoreCard();
        }

        async function burst() {
            stage = 'burst';
            const dialog = document.createElement('dialog');
            dialog.className = 'photo-burst';
            dialog.setAttribute('aria-label', photo.alt);
            const rays = document.createElement('div');
            rays.className = 'photo-burst-rays';
            const big = new Image();
            big.alt = photo.alt;
            big.src = photo.src;
            const word = document.createElement('span');
            word.className = 'photo-burst-word';
            word.textContent = '두둥!';
            dialog.append(rays, big, word);
            dialog.addEventListener('close', () => {
                dialog.remove();
                restoreCard();
                stage = 'swapped';
            }, { once: true });

            /* Where the card photo sits, relative to the big one. */
            const atCard = (size, turn) => {
                const small = photo.getBoundingClientRect();
                const x = small.left + small.width / 2 - dialog.clientWidth / 2;
                const y = small.top + small.height / 2 - dialog.clientHeight / 2;
                const scale = size * photo.offsetWidth / big.offsetWidth;
                return `translate(${x}px, ${y}px) scale(${scale}) rotate(${turn}deg)`;
            };
            const atFull = (size, turn) => `translate(0px, 0px) scale(${size}) rotate(${turn}deg)`;

            document.body.append(dialog);
            dialog.showModal();
            photo.style.visibility = 'hidden';

            if (!reducedMotion.matches) {
                rays.animate([{ rotate: '0deg' }, { rotate: '360deg' }], { duration: 24000, iterations: Infinity });
                rays.animate([{ opacity: 0 }, { opacity: 0, offset: 0.2 }, { opacity: 1 }], { duration: 700 });
                word.animate([
                    { transform: 'rotate(-40deg) scale(0)' },
                    { transform: 'rotate(4deg) scale(1.5)', offset: 0.55 },
                    { transform: 'rotate(-10deg) scale(1)' }
                ], { duration: 450, delay: 850, easing: 'ease-out', fill: 'backwards' });
                const big0 = scaleAt(puffs);
                await big.animate([
                    { transform: atCard(big0, 0) },
                    { transform: atCard(big0 * 0.6, -25), offset: 0.18 }, /* wind-up */
                    { transform: atFull(1.25, 738), offset: 0.62 },
                    { transform: atFull(0.86, 710), offset: 0.74 },
                    { transform: atFull(1.08, 724), offset: 0.85 },
                    { transform: atFull(0.97, 719), offset: 0.94 },
                    { transform: atFull(1, 720) }
                ], { duration: 1400, easing: 'linear' }).finished;
            }

            /* Listen only now, so leftover fast clicks do not close it at once. */
            dialog.addEventListener('click', async () => {
                if (!reducedMotion.matches) {
                    rays.animate([{}, { opacity: 0 }], { duration: 450, fill: 'forwards' });
                    word.style.display = 'none';
                    dialog.style.background = 'transparent';
                    await big.animate([{ transform: atFull(1, 0) }, { transform: atCard(1, -360) }],
                        { duration: 450, easing: 'ease-in' }).finished;
                }
                dialog.close();
            }, { once: true });
        }
    });
})();
