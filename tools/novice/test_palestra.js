#!/usr/bin/env node
/* Test della palestra (Playwright).
   Uso: node tools/novice/test_palestra.js dist/C89_piramide.html [schermata375.png]
   Esce con 0 solo se tutti i casi passano. */
const path = require('path');
const { chromium } = require('playwright');

const file = process.argv[2];
const shot = process.argv[3];
if (!file) { console.error('uso: node test_palestra.js dist/C89_piramide.html [schermata.png]'); process.exit(2); }
const URL = 'file://' + path.resolve(file);

let fail = 0;
function ok(cond, nome, extra) {
  if (cond) console.log('ok     ' + nome);
  else { console.log('FALLITO ' + nome + (extra ? ' -> ' + extra : '')); fail = 1; }
}

async function pagina(browser, hash, opts) {
  opts = opts || {};
  const ctx = await browser.newContext({ viewport: opts.viewport || { width: 1000, height: 800 } });
  const page = await ctx.newPage();
  page.errori = [];
  page.on('pageerror', e => page.errori.push('pageerror: ' + e.message));
  page.on('console', m => { if (m.type() === 'error') page.errori.push('console: ' + m.text()); });
  if (opts.init) await page.addInitScript(opts.init);
  await page.goto(URL + (hash || ''));
  return page;
}

/* visibile: attende fino a 1,5 s; per i controlli negativi si usa nascosto (nessuna attesa) */
const visibile = (page, sel) => page.locator(sel).first().waitFor({ state: 'visible', timeout: 1500 }).then(() => true, () => false);
const nascosto = async (page, sel) => !(await page.locator(sel).first().isVisible());
const btn = (page, nome) => page.getByRole('button', { name: nome, exact: true });

(async () => {
  const browser = await chromium.launch();
  try {
    /* 1. #palestra aperto da zero: almeno una voce, contatore, tasto in testata */
    let p = await pagina(browser, '#palestra');
    const voci = await p.locator('.pli').count();
    ok(voci >= 1, '#palestra mostra almeno una voce', 'voci=' + voci);
    const cont = (await p.locator('#pl-cnt').textContent()).trim();
    ok(/^\d+ esercizi[o]?$/.test(cont), 'contatore "N esercizi"', cont);
    ok(await visibile(p, '.top [data-go="palestra"]'), 'pulsante Palestra in testata');
    ok(await visibile(p, '.pli .chip'), 'chip di lezione/schema nella lista');

    /* 2. filtro che non trova nulla */
    await p.selectOption('#f-g', '3');
    ok((await p.locator('#pl-list').textContent()).includes('nessun esercizio con questi filtri'),
       'filtro difficoltà senza risultati: messaggio');
    ok(await p.locator('.pli').count() === 0, 'nessuna voce con il filtro vuoto');
    await p.selectOption('#f-g', '');
    ok(await p.locator('.pli').count() === voci, 'azzerato il filtro tornano le voci');
    await p.selectOption('#f-st', 'fatti');
    ok(await p.locator('.pli').count() === 0, 'filtro "fatti" vuoto all\'inizio');
    await p.selectOption('#f-st', 'dafare');
    ok(await p.locator('.pli').count() === voci, 'filtro "da fare" mostra tutto all\'inizio');
    await p.selectOption('#f-st', '');
    await p.selectOption('#f-lez', 'cicli');
    ok(await p.locator('.pli').count() === 1, 'filtro per lezione (cicli) trova P.000');
    ok(await p.locator('#f-lez option').count() === 2, 'il filtro lezione offre solo le lezioni presenti (tutti + 1)');
    await p.selectOption('#f-lez', '');
    await p.selectOption('#f-sch', 'contatore');
    ok(await p.locator('.pli').count() === 1, 'filtro per schema (contatore) trova P.000');
    await p.selectOption('#f-sch', '');
    await p.selectOption('#f-g', '1');
    ok(await p.locator('.pli').count() === 1, 'filtro difficoltà 1 trova P.000');
    await p.selectOption('#f-g', '');
    ok(p.errori.length === 0, 'nessun errore in console (lista)', p.errori.join(' | '));
    await p.context().close();

    /* 3. #P.000 aperto direttamente */
    p = await pagina(browser, '#P.000');
    ok(await visibile(p, '#pex h1'), '#P.000 diretto: titolo visibile');
    const h1 = (await p.locator('#pex h1').textContent()) || '';
    ok(h1.trim().length > 0, '#P.000: titolo non vuoto', h1);
    ok(await visibile(p, '#pex .prova'), '#P.000: riquadro Prova con visibile');

    /* 4. indizi in sequenza */
    ok(await btn(p, 'Indizio 1').isVisible(), 'Indizio 1 subito disponibile');
    ok(!(await btn(p, 'Indizio 2').isVisible()), 'Indizio 2 non visibile prima di Indizio 1');
    ok(!(await btn(p, 'Soluzione').isVisible()), 'Soluzione non visibile prima di Indizio 2');
    ok(await nascosto(p, '#pex .ind1'), 'testo di Indizio 1 nascosto');
    await btn(p, 'Indizio 1').click();
    ok(await visibile(p, '#pex .ind1'), 'dopo il clic Indizio 1 è visibile');
    ok(await btn(p, 'Indizio 2').isVisible(), 'ora compare Indizio 2');
    ok(!(await btn(p, 'Soluzione').isVisible()), 'Soluzione ancora nascosta');
    ok(await p.locator('#pex .ind1 a[href^="#schema-"]').count() >= 1, 'Indizio 1 ha il link alla scheda');
    await btn(p, 'Indizio 2').click();
    ok(await visibile(p, '#pex .ind2'), 'Indizio 2 visibile');
    await btn(p, 'Soluzione').click();
    ok(await visibile(p, '#pex details.sol > :not(summary)'), 'soluzione visibile');
    ok(await p.evaluate(() => localStorage.getItem('c89p:aiuto:P.000')) === '3', 'aiuto salvato = 3');
    await p.reload();
    ok(await visibile(p, '#pex .ind1') && await visibile(p, '#pex .ind2'), 'dopo ricarica gli indizi aperti restano');
    ok(await visibile(p, '#pex details.sol > :not(summary)'), 'dopo la ricarica anche la soluzione resta aperta');

    /* 5. segna come fatto + ricarica */
    await btn(p, 'Segna come fatto').click();
    ok(await p.evaluate(() => localStorage.getItem('c89p:fatto:P.000')) === '1', 'chiave c89p:fatto:P.000 = 1');
    await p.reload();
    ok(await visibile(p, '#pex .done-b'), 'dopo la ricarica resta fatto');
    await p.goto(URL + '#palestra');
    ok(await visibile(p, '.pli.fatto'), 'la lista segna l\'esercizio come fatto');
    await p.selectOption('#f-st', 'fatti');
    ok(await p.locator('.pli').count() >= 1, 'filtro "fatti" lo trova');
    await p.selectOption('#f-st', 'dafare');
    ok((await p.locator('#pl-list').textContent()).includes('nessun esercizio con questi filtri'),
       'fatto: il filtro "da fare" non lo mostra più');
    ok(p.errori.length === 0, 'nessun errore in console (esercizio)', p.errori.join(' | '));

    /* 6. collegamenti: chip e schede */
    await p.goto(URL + '#palestra');
    await p.selectOption('#f-st', '');
    await p.locator('.pli a.t').first().click();
    ok(/#P\.\d+$/.test(p.url()), 'clic su una voce apre #P.NNN', p.url());
    ok(await p.locator('#pex .meta .chip').count() >= 2, 'chip di lezione e schema come link');
    await p.locator('#pex .meta .chip[data-go^="schema-"]').first().click();
    ok(await visibile(p, '#sch h1') && /#schema-/.test(p.url()), 'chip schema apre la scheda');
    ok(await p.locator('#sch a[href^="#P."]').count() >= 1, 'la scheda elenca l\'esercizio della palestra');
    await p.locator('#sch a[href^="#P."]').first().click();
    ok(await visibile(p, '#pex h1'), 'dalla scheda si torna all\'esercizio');
    await p.locator('#pex .meta .chip[data-go="cicli"]').first().click();
    ok(await visibile(p, '#les h1'), 'chip lezione apre la lezione');
    await p.goto(URL + '#schema-contatore');
    ok(await visibile(p, '#sch h1'), '#schema-ID aperto da zero');
    await p.context().close();

    /* 7. localStorage che lancia eccezioni */
    const rotto = () => {
      Storage.prototype.getItem = function () { throw new Error('storage rotto'); };
      Storage.prototype.setItem = function () { throw new Error('storage rotto'); };
    };
    p = await pagina(browser, '#palestra', { init: rotto });
    ok(await p.locator('.pli').count() >= 1, 'storage rotto: la lista si apre');
    await p.locator('.pli a.t').first().click();
    ok(await visibile(p, '#pex h1'), 'storage rotto: l\'esercizio si apre');
    await btn(p, 'Indizio 1').click();
    ok(await visibile(p, '#pex .ind1'), 'storage rotto: gli indizi funzionano nella sessione');
    await btn(p, 'Segna come fatto').click();
    await p.goto(URL + '#programma');
    ok(await visibile(p, '#les h1'), 'storage rotto: le lezioni si aprono');
    ok(p.errori.length === 0, 'storage rotto: nessun errore in console', p.errori.join(' | '));
    await p.context().close();

    /* 8. 375 px: niente scorrimento orizzontale */
    for (const h of ['#palestra', '#P.000', '']) {
      p = await pagina(browser, h, { viewport: { width: 375, height: 700 } });
      await p.waitForTimeout(100);
      const d = await p.evaluate(() => [document.documentElement.scrollWidth, window.innerWidth]);
      ok(d[0] <= d[1], '375px senza scorrimento orizzontale (' + (h || 'mappa') + ')', d.join('>'));
      if (shot && h === '#P.000') {
        await btn(p, 'Indizio 1').click();
        await p.screenshot({ path: shot.replace(/(\.png)?$/, '-esercizio.png'), fullPage: true });
      }
      if (shot && h === '#palestra') await p.screenshot({ path: shot.replace(/(\.png)?$/, '-lista.png'), fullPage: true });
      await p.context().close();
    }
  } catch (e) {
    console.log('ERRORE nel test: ' + e.message);
    fail = 1;
  }
  await browser.close();
  console.log(fail ? 'TEST FALLITI' : 'TUTTI I TEST PASSATI');
  process.exit(fail);
})();
