// The movement and the search of the pages in this folder. Without this file, or with "reduce motion",
// every scene is an ordinary section that shows its last state.
const root = document.documentElement;
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const turkish = root.lang === 'tr';
const all = (selector, from = document) => [...from.querySelectorAll(selector)];
const clamp = (value, low = 0, high = 1) => Math.min(high, Math.max(low, value));
const smooth = (value) => value * value * (3 - 2 * value);
const number = (value, digits) =>
	value.toLocaleString(turkish ? 'tr-TR' : 'en-US', { minimumFractionDigits: digits, maximumFractionDigits: digits, useGrouping: false });
root.classList.add('js');
if (calm) root.classList.add('still');

// ---- scenes: how far each one is scrolled, 0 to 1
const play = {};
// The steps of a scene follow the finger: each one rests with a slow drift in the middle of its
// share and travels to the next one in the rest, so that no stretch of scrolling looks stuck.
// On a phone the travel takes nearly the whole share and is almost even: a thumb sees the content
// go along with it, where a wheel turns in jumps anyway.
const phone = matchMedia('(max-width: 40rem)');
const pace = (away) => {
	if (!phone.matches) return smooth(clamp((away - 0.28) / 0.44));
	const share = clamp((away - 0.08) / 0.84);
	return 0.75 * share + 0.25 * smooth(share);
};
const travel = (scene, progress) => {
	const lists = all('.acts', scene);
	const count = lists[0].children.length;
	const now = Math.min(count - 1, Math.floor(progress * count));
	if (!calm) {
		lists.forEach((list) => [...list.children].forEach((part, index) => {
			const away = progress * count - 0.5 - index;
			const first = index === 0 && away < 0;
			const last = index === count - 1 && away > 0;
			const far = Math.sign(away) * pace(Math.abs(away));
			const offset = 0.14 * away + (first || last ? 0 : 0.86 * far);
			part.style.setProperty('--off', (-offset).toFixed(4));
			part.style.opacity = clamp(1.25 - Math.abs(offset) * 2.3).toFixed(3);
		}));
	}
	act(scene, now);
	return now;
};
const act = (scene, now) => {
	if (scene.dataset.act === String(now)) return;
	scene.dataset.act = now;
	all('.acts', scene).forEach((acts) => [...acts.children].forEach((part, index) => {
		part.classList.toggle('on', index === now);
		part.setAttribute('aria-hidden', index !== now);
	}));
};

// the strands: waves that lie down as lanes
play.open = (scene) => {
	const canvas = scene.querySelector('canvas');
	const pen = canvas.getContext('2d');
	const colours = ['#ff2e7e', '#ff6a45', '#ffab1f', '#12b395', '#3f6bff', '#7b2ff0'];
	const count = 42;
	let width, height, seen = true, progress = 0;
	const size = () => {
		const ratio = Math.min(devicePixelRatio || 1, 2);
		width = canvas.clientWidth;
		height = canvas.clientHeight;
		canvas.width = width * ratio;
		canvas.height = height * ratio;
		pen.setTransform(ratio, 0, 0, ratio, 0, 0);
	};
	const draw = (time) => {
		pen.clearRect(0, 0, width, height);
		const flat = smooth(clamp(progress * 1.25));
		const step = Math.max(14, width / 60);
		for (let i = 0; i < count; i += 1) {
			const share = i / (count - 1);
			const lane = height * (0.42 + 0.13 * Math.floor(share * 4.99));
			const base = height * (0.12 + share * 0.86);
			const swing = height * (0.1 + 0.09 * Math.sin(i * 1.7)) * (1 - flat);
			pen.beginPath();
			for (let x = -step; x <= width + step; x += step) {
				const wave = Math.sin(x * 0.0042 + i * 0.21 + time * 0.00034) + 0.5 * Math.sin(x * 0.0091 - i * 0.33 + time * 0.00021);
				const y = base + (lane - base) * flat + wave * swing;
				x < 0 ? pen.moveTo(x, y) : pen.lineTo(x, y);
			}
			pen.strokeStyle = colours[Math.floor(share * 5.99)];
			pen.globalAlpha = (width < 700 ? 0.34 : 0.5) + flat * 0.3;
			pen.lineWidth = 1.6 + flat * 2.6;
			pen.stroke();
		}
	};
	const loop = (time) => {
		if (!seen) return;
		draw(time);
		requestAnimationFrame(loop);
	};
	size();
	addEventListener('resize', () => { size(); if (calm) draw(0); });
	if (calm) {
		draw(0);
		return () => {};
	}
	new IntersectionObserver(([entry]) => {
		const before = seen;
		seen = entry.isIntersecting;
		if (seen && !before) requestAnimationFrame(loop);
	}).observe(scene);
	requestAnimationFrame(loop);
	return (now) => { progress = now; };
};

// lanes: the longer the bar, the faster; the fastest one fills its lane
const race = (list, times, share) => {
	const best = Math.min(...Object.values(times));
	all('.lane', list).forEach((lane) => {
		lane.style.setProperty('--w', (best / times[lane.dataset.name]) * share);
	});
};
const label = (list, times) => all('.lane', list).forEach((lane) => {
	const time = times[lane.dataset.name];
	lane.querySelector('.ms').textContent = number(time, time < 100 ? 1 : 0) + ' ms';
});
play.race = (scene) => {
	const list = scene.querySelector('.lanes');
	const rounds = JSON.parse(scene.dataset.rounds);
	return (progress) => {
		const now = Math.min(rounds.length - 1, Math.floor(progress * rounds.length));
		if (scene.dataset.act !== String(now)) label(list, rounds[now]);
		travel(scene, progress);
		const local = progress * rounds.length - now;
		// a round ends with short bars again, so that the next one does not start with a jump
		const leave = now < rounds.length - 1 ? clamp((1 - local) / 0.2) : 1;
		race(list, rounds[now], smooth(clamp(local * 1.7 + (now ? 0 : 0.12))) * smooth(leave));
	};
};

play.rounds = (scene) => {
	const dots = all('.dots i', scene);
	return (progress) => {
		const lit = Math.round(clamp(progress * 1.25) * dots.length);
		dots.forEach((dot, index) => dot.classList.toggle('on', index < lit));
	};
};

// eight jobs, four workers
play.flow = (scene) => {
	const plant = scene.querySelector('.plant');
	const balls = all('.ball', plant);
	const workers = all('.worker', plant);
	const total = plant.querySelector('.sum b');
	workers.forEach((worker, index) => { worker.style.top = 6 + index * 24 + '%'; });
	const place = (from, to, share) => from + (to - from) * smooth(share);
	return (progress) => {
		const { clientWidth: width, clientHeight: height } = plant;
		let sum = 0;
		balls.forEach((ball, index) => {
			const time = clamp(progress * 2.1 - 0.05 - index * 0.115);
			const [there, back] = [clamp(time * 2.6), clamp(time * 2.6 - 1.5)];
			const row = (0.14 + (index % 4) * 0.24) * height;
			const x = back > 0 ? place(0.5, 0.83, back) : place(0.085, 0.5, there);
			const y = back > 0 ? place(row, 0.5 * height, back) : place((0.13 + index * 0.092) * height, row, there);
			ball.style.transform = `translate(calc(${x * width}px - 50%), calc(${y}px - 50%)) scale(${1 - clamp(back * 4 - 3)})`;
			const n = index + 1;
			ball.textContent = there >= 1 ? n * n : n;
			if (back >= 1) sum += n * n;
		});
		total.textContent = sum;
	};
};

play.catch = (scene) => (progress) => travel(scene, progress);

play.tour = (scene) => (progress) => travel(scene, progress);

// the road is painted down to a line at two thirds of the window
play.road = (scene) => {
	const stops = all('li', scene);
	return () => stops.forEach((stop) => {
		const box = stop.getBoundingClientRect();
		const share = clamp((innerHeight * 0.66 - box.top) / box.height);
		stop.style.setProperty('--q', calm ? 1 : share.toFixed(3));
		stop.classList.toggle('on', calm || share > 0.3);
	});
};

play.keep = (scene) => {
	const cells = all('.cells i', scene);
	return (progress) => {
		const gone = clamp(progress * 1.3 - 0.1) * cells.length;
		cells.forEach((cell) => cell.classList.toggle('gone', Number(cell.dataset.order) < gone));
	};
};

const scenes = all('[data-scene]').map((scene) => ({
	scene,
	pinned: Boolean(scene.querySelector('.stage')),
	run: play[scene.dataset.scene]?.(scene) ?? (() => {}),
}));
let asked = false;
const update = () => {
	asked = false;
	root.style.setProperty('--read', clamp(scrollY / Math.max(1, root.scrollHeight - innerHeight)));
	for (const { scene, pinned, run } of scenes) {
		const box = scene.getBoundingClientRect();
		if (box.bottom < -200 || box.top > innerHeight + 200) continue;
		const progress = pinned
			? clamp(-box.top / Math.max(1, box.height - innerHeight))
			: clamp((innerHeight - box.top) / (innerHeight + box.height));
		scene.style.setProperty('--p', progress.toFixed(4));
		run(progress);
	}
};
if (calm) {
	scenes.forEach(({ scene, run }) => run(scene.dataset.scene === 'race' || scene.dataset.scene === 'catch' ? 0.45 : 1));
} else {
	const ask = () => { if (!asked) { asked = true; requestAnimationFrame(update); } };
	addEventListener('scroll', ask, { passive: true });
	addEventListener('resize', ask);
	update();
}
// ---- the button at the bottom: one press, one scene
const down = document.createElement('button');
down.type = 'button';
down.className = 'down';
down.innerHTML = '<span class="steps" aria-hidden="true"></span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 9 7 7 7-7"/></svg>';
document.querySelector('main').after(down);
const sections = all('main > section');
const topOf = (element) => element.getBoundingClientRect().top + scrollY;
const middle = (element) => {
	const height = element.offsetHeight;
	return topOf(element) - Math.max(0, (innerHeight - height) / 2);
};
// Where a press can stop. `from` marks a scene that plays while it is scrolled through.
const stops = () => sections.flatMap((section) => {
	const top = topOf(section);
	const name = section.dataset.scene;
	if (calm) return name === 'tour' ? [...section.querySelector('.acts').children].map((part) => ({ y: topOf(part) - 100 })) : [{ y: top }];
	if (name === 'road') return all('li', section).map((stop, index) => ({ y: index ? topOf(stop) - innerHeight * 0.36 : top }));
	// what is taller than the window gets a second stop at its end
	if (section.matches('.ten') && section.offsetHeight > innerHeight + 60) return [{ y: top }, { y: top + section.offsetHeight - innerHeight }];
	if (!section.querySelector('.stage')) return [{ y: name ? middle(section) : top }];
	const way = section.offsetHeight - innerHeight;
	if (name === 'open') return [{ y: top }];
	const steps = section.querySelector('.acts')?.children.length;
	if (!steps) return [{ y: top + way * 0.94, from: top }];
	const rest = name === 'race' ? 0.7 : 0.5; // the bars need a little longer
	return Array.from({ length: steps }, (_, index) => ({ y: top + (way * (index + rest)) / steps }));
});
let ride = 0;
const glide = (to, time) => new Promise((done) => {
	const [mine, from, start] = [++ride, scrollY, performance.now()];
	const step = (now) => {
		if (mine !== ride) return done(false);
		const share = clamp((now - start) / time);
		scrollTo({ top: from + (to - from) * smooth(share), behavior: 'instant' });
		share < 1 ? requestAnimationFrame(step) : done(true);
	};
	requestAnimationFrame(step);
});
for (const name of ['wheel', 'touchstart', 'keydown']) addEventListener(name, () => { ride += 1; }, { passive: true });
down.addEventListener('click', async () => {
	const next = stops().find(({ y }) => y > scrollY + 24);
	if (!next) return;
	if (calm) return scrollTo({ top: next.y, behavior: 'instant' });
	if (next.from === undefined) return void glide(next.y, phone.matches ? 1200 : 850);
	if (next.from > scrollY && !(await glide(next.from, 700))) return;
	glide(next.y, 2600);
});
const guide = () => {
	const section = sections.findLast((one) => one.getBoundingClientRect().top <= innerHeight / 2) ?? sections[0];
	down.classList.toggle('away', section.matches('.block, .how, .end'));
	down.tabIndex = section.matches('.block, .how, .end') ? -1 : 0;
	const count = calm ? 0 : section.querySelector('.acts')?.children.length ?? 0;
	const now = Number(section.dataset.act ?? 0);
	const steps = down.firstChild;
	if (steps.childElementCount !== count) steps.innerHTML = '<i></i>'.repeat(count);
	[...steps.children].forEach((dot, index) => dot.classList.toggle('on', index === now));
	down.setAttribute('aria-label', (turkish ? 'Sonraki sahne' : 'Next scene') + (count ? ` (${now + 1}/${count})` : ''));
};
addEventListener('scroll', () => requestAnimationFrame(guide), { passive: true });
addEventListener('resize', guide);
guide();

const watch = new IntersectionObserver((entries) => entries.forEach((entry) => {
	if (entry.isIntersecting) entry.target.classList.add('seen');
}), { threshold: 0.2 });
all('.bars').forEach((bars) => watch.observe(bars));

// ---- the speed page: saQut against one language, and one program in detail
const speed = document.querySelector('[data-speed]');
if (speed) {
	const programs = JSON.parse(document.getElementById('programs').textContent);
	const duel = speed.querySelector('.duel');
	const rows = all('button', duel);
	const against = (name) => {
		all('.pick [data-against]').forEach((button) => button.setAttribute('aria-pressed', button.dataset.against === name));
		const ratios = programs.map((program) => program.times[name] / program.times.saQut);
		const reach = Math.max(2, ...ratios.map((ratio) => Math.abs(Math.log2(ratio))).map((value) => 2 ** value));
		duel.querySelector('.axis').innerHTML = `<span></span><span></span>`;
		const [left, right] = duel.querySelectorAll('.axis span');
		left.textContent = turkish ? `${name} hızlı` : `${name} faster`;
		right.textContent = turkish ? 'saQut hızlı' : 'saQut faster';
		rows.map((row, index) => [row, ratios[index]]).sort((a, b) => b[1] - a[1]).forEach(([row, ratio]) => {
			const less = ratio < 1;
			row.classList.toggle('less', less);
			row.style.setProperty('--s', Math.abs(Math.log2(ratio)) / Math.log2(reach));
			const shown = less ? 1 / ratio : ratio;
			const text = number(shown, shown < 10 ? 2 : 0) + (turkish ? ' kat' : '×');
			row.querySelector('b').textContent = Math.abs(ratio - 1) < 0.005 ? (turkish ? 'aynı' : 'equal') : text;
			duel.append(row);
		});
	};
	all('.pick [data-against]').forEach((button) => button.addEventListener('click', () => against(button.dataset.against)));
	const detail = document.querySelector('.detail');
	const list = detail.querySelector('.lanes');
	let turn = 0;
	const show = (name) => {
		const { times, title, text, note } = programs.find((program) => program.name === name);
		all('[data-program]').forEach((button) => button.setAttribute('aria-pressed', button.dataset.program === name));
		detail.querySelector('h3').textContent = title;
		detail.querySelector('.what').textContent = text;
		detail.querySelector('.note').textContent = note;
		const lanes = all('.lane', list).sort((a, b) => times[a.dataset.name] - times[b.dataset.name]);
		list.append(...lanes);
		label(list, times);
		if (calm) return race(list, times, 1);
		const [mine, start] = [++turn, performance.now()];
		const run = (time) => {
			if (mine !== turn) return;
			const share = clamp((time - start) / 900);
			race(list, times, 1 - (1 - share) ** 3);
			if (share < 1) requestAnimationFrame(run);
		};
		requestAnimationFrame(run);
	};
	all('.pick [data-program]').forEach((button) => button.addEventListener('click', () => show(button.dataset.program)));
	rows.forEach((row) => row.addEventListener('click', () => {
		show(row.dataset.name);
		detail.scrollIntoView({ block: 'center', behavior: calm ? 'auto' : 'smooth' });
	}));
	against('Go');
	// links to one program of the older page, which is now one address below
	if (location.hash && !document.getElementById(decodeURIComponent(location.hash.slice(1)))) location.replace('programs/' + location.hash);
	show('fib');
}

// ---- copy the install command
all('[data-copy]').forEach((button) => button.addEventListener('click', async () => {
	await navigator.clipboard.writeText(document.getElementById(button.dataset.copy).textContent.trim());
	const before = button.textContent;
	button.textContent = turkish ? 'Kopyalandı' : 'Copied';
	setTimeout(() => { button.textContent = before; }, 1600);
}));

// ---- search: the Pagefind index of the documentation
const dialog = document.querySelector('dialog');
const input = dialog.querySelector('input');
const found = document.getElementById('found');
const say = (text) => { found.innerHTML = '<p></p>'; found.firstChild.textContent = text; };
let engine;
const openSearch = async () => {
	dialog.showModal();
	input.focus();
	try {
		engine ??= await import('/pagefind/pagefind.js');
		await engine.init();
	} catch {
		engine = undefined;
		say(turkish ? 'Arama açılamadı. Belgeler menüsünden göz atabilirsiniz.' : 'Search could not start. You can browse the documentation instead.');
	}
};
all('[data-search]').forEach((button) => button.addEventListener('click', openSearch));
addEventListener('keydown', (event) => {
	const typing = /^(INPUT|TEXTAREA)$/.test(document.activeElement?.tagName);
	if ((event.key === '/' && !typing) || (event.key.toLowerCase() === 'k' && (event.ctrlKey || event.metaKey))) {
		event.preventDefault();
		if (!dialog.open) openSearch();
	}
});
dialog.addEventListener('click', (event) => { if (event.target === dialog) dialog.close(); });
input.addEventListener('input', async () => {
	const words = input.value.trim();
	if (!engine || !words) return void (found.innerHTML = '');
	const answer = await engine.debouncedSearch(words, {}, 160);
	if (!answer || input.value.trim() !== words) return;
	const pages = await Promise.all(answer.results.slice(0, 8).map((result) => result.data()));
	if (input.value.trim() !== words) return;
	if (!pages.length) return say(turkish ? `“${words}” için sonuç yok.` : `Nothing found for “${words}”.`);
	found.innerHTML = '';
	for (const page of pages) {
		const link = document.createElement('a');
		link.href = page.url;
		link.append(Object.assign(document.createElement('strong'), { textContent: page.meta.title }));
		link.append(Object.assign(document.createElement('small'), { innerHTML: page.excerpt })); // Pagefind escapes it
		found.append(link);
	}
});
