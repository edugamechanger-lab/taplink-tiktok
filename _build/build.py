"""Сборка трех таплинков Марго из одного шаблона.

Меняешь ссылки и состав карточек здесь -> запускаешь -> получаешь
index.html для каждой площадки. Дизайн живет в template.html.
"""
import os, sys

GH = 'https://edugamechanger-lab.github.io'

# ---------- ВСЕ ЛИД-МАГНИТЫ (описание карточки один раз) ----------
# page: ведет на страницу с промптом (+ ?from=площадка, страница сама подставит TG-ссылку)
# tg:   ведет сразу в Telegram (ссылка своя для каждой площадки, см. PLATFORMS)
CARDS = {
  'halloween': dict(page=f'{GH}/halloween-escape-room/', cls='card-halloween',
      tag='Игра на уроке · Квест', title='Halloween Escape Room',
      desc='Квест-комната по вашей теме: 4 готовые комнаты и метапромпт.',
      icon='<path d="M14 6c-1-2 0-4 2-4" stroke="#39816C"/><ellipse cx="9" cy="16" rx="6" ry="8" fill="#ffb26b"/><ellipse cx="19" cy="16" rx="6" ry="8" fill="#ffb26b"/><ellipse cx="14" cy="16" rx="5" ry="9" fill="#ffc48a"/><path d="M10 14l2 2h-3zM18 14l-2 2h3zM10 20c2 2 6 2 8 0"/>'),
  'map': dict(page=f'{GH}/karta-probelov/', cls='card-map',
      tag='Пробелы в знаниях', title='Карта пробелов',
      desc='Найдите, что стоит повторить и разобрать на уроке.',
      icon='<path d="m3 6 7-3 8 3 7-3v19l-7 3-8-3-7 3z" fill="#ffe3a0"/><path d="M10 3v19M18 6v19"/><circle cx="14" cy="13" r="3" fill="#b5a4ff"/><path d="M14 16v3"/>'),
  'homework': dict(page=f'{GH}/domashka_s_ii/', cls='card-homework',
      tag='Домашняя работа', title='Домашка, которую нельзя сделать одним запросом к ИИ',
      desc='Для заданий, в которых нужно думать самому.',
      icon='<path d="M6 3h15v22H6z" fill="#ffdf82"/><path d="M10 9h7M10 14h7M10 19h4"/>'),
  'time': dict(page=f'{GH}/10_minut_do_uroka/', cls='card-time',
      tag='Быстрая подготовка', title='До урока 10 минут. Что делаем?',
      desc='Когда времени мало, а урок уже скоро.',
      icon='<circle cx="14" cy="15" r="10" fill="#e1d8ff"/><path d="M14 9v6l4 2M10 2h8"/>'),
  'book': dict(page=f'{GH}/Stranitsa_uchebnika_v_urok/', cls='card-book',
      tag='Работа с учебником', title='Урок по странице учебника',
      desc='Фото страницы превращается в готовый сценарий урока.',
      icon='<path d="M14 7C10 4 5 4 2 5v18c4-1 8-1 12 2 4-3 8-3 12-2V5c-3-1-8-1-12 2v18" fill="#b8e5d6"/>'),
  'detective': dict(cls='card-detective',
      tag='Игра на уроке · Telegram', title='Детектив',
      desc='Урок как расследование: улики нужно заработать знаниями.',
      icon='<circle cx="11" cy="11" r="7" fill="#bfeee7"/><path d="m16 16 9 9" stroke="#ffb73f" stroke-width="4"/><path d="M8 9c0-2 2-3 4-3"/>'),
  'imaginarium': dict(cls='card-imag',
      tag='Игра на уроке · Telegram', title='Имаджинариум',
      desc='Игра в ассоциации по картинкам на материале урока.',
      icon='<rect x="3" y="6" width="13" height="18" rx="2" fill="#ffd6e7" transform="rotate(-8 9 15)"/><rect x="11" y="4" width="13" height="18" rx="2" fill="#fff" /><path d="M14 17l3-4 2 2 2-3 2 5z" fill="#f2a5c4" stroke="none"/><circle cx="16" cy="9" r="1.6" fill="#F6C760" stroke="none"/><rect x="11" y="4" width="13" height="18" rx="2"/>'),
  'millionaire': dict(cls='card-million',
      tag='Игра на уроке · Telegram', title='Кто хочет стать миллионером',
      desc='Знакомое шоу как повторение темы.',
      icon='<path d="M7 4h14l4 6-11 15L3 10z" fill="#c9d6ff"/><path d="M3 10h22M10 4l4 21 4-21M7 4l3 6M21 4l-3 6"/>'),
  'five': dict(cls='card-five',
      tag='Экономия времени · Telegram', title='5 уроков в 2',
      desc='Подробности в посте в Telegram.',
      icon='<rect x="3" y="5" width="22" height="19" rx="3" fill="#e6f7f1"/><path d="M3 10h22M9 3v4M19 3v4"/><path d="M9 15h3M15 15h4M9 19h3"/>'),
  'gonka': dict(page=f'{GH}/trenazher-gonka/', cls='card-gonka',
      tag='Игра на уроке · Тренажёр', title='Тренажёр-гонка',
      desc='Метапромпт: ИИ за 7 вопросов собирает гонку-тренажёр по вашей теме.',
      icon='<circle cx="14" cy="14" r="11" fill="#ffd9a0"/><path d="M14 6v3M14 19v3M6 14h3M19 14h3" stroke-width="2.4"/><path d="M9 17l5-9 5 9z" fill="#fff" stroke="#E57F3C"/>'),
}

# ---------- ИДЕИ ДЛЯ УРОКА: одинаковые на всех площадках ----------
LESSON_CARDS = ['halloween','map','five','imaginarium','millionaire','time','homework','book','detective']

# ---------- ПРАКТИКУМ «От идеи до интерактива» (плашка под монстриком) ----------
# у каждой площадки своя ссылка на бота: practicum='...' в PLATFORMS (False = плашки нет)

# ---------- ВИДЕОУРОК НА YOUTUBE (плашка под практикумом, во всех таплинках; None = убрать) ----------
VIDEOS = [  # сверху вниз; пустой список = плашек нет
  dict(id='neJI9_oUnAM', tag='Видеообзор · YouTube · 9 минут',
       title='80+ ИИ-инструментов для учителя в одном сервисе',
       desc='Самые полезные функции: планы уроков, рабочие листы, тесты и задания под разный уровень учеников. С чего начать, чтобы не тратить часы на изучение.'),
  dict(id='STZqrAr_ktE', tag='Бесплатный видеоурок · YouTube',
       title='Целый урок из одной страницы учебника',
       desc='Загружаете фото страницы в бесплатную нейросеть Qwen и получаете план, объяснение, задания и мини-игру. А потом превращаете все в интерактив. Пошагово, чтобы повторить со своей темой.'),
]

import re as _re
def NB(s):
    s = _re.sub(r'(?<![\wа-яё])(в|во|на|за|и|с|со|к|по|из|от|до|без|для|не|что|как|а|о|у|ИИ)\s', lambda m: m.group(1) + '\u00a0', s, flags=_re.I)
    return _re.sub(r'(\d)\s+(?=[а-яё])', '\\1\u00a0', s, flags=_re.I)

# ---------- ВИДЕО СВЕРХУ (только TikTok: вместо монстрика) ----------
TOP_10_TASKS = dict(id='zg3Vn8Tn3ys', tag='Видео · YouTube',
       title='10 задач учителя, которые ИИ делает за 5 минут',
       desc='Какие рутинные задачи отдать нейросети уже сегодня, чтобы освободить вечер.')
TOP_TEST_8MIN = dict(id='5R-IGhjypPk', tag='Бесплатный видеоурок · YouTube',
       title='Тест в интерактив за 8 минут в бесплатной нейронке',
       desc='Превращаете обычный тест в интерактивный тренажёр без программирования. Показываю по шагам, чтобы повторить со своей темой.')

# ---------- ПЛОЩАДКИ ----------
# cards: порядок карточек; tg: ссылки для карточек, ведущих сразу в Telegram
# hidden: карточки, которые пока выключены (появятся, когда уберешь из списка)
PLATFORMS = {
  'tiktok': dict(repo='taplink-tiktok',
      monster='https://t.me/EdhackMargo_bot?start=dl-1792922701a5f233ef4024',
      channel='https://t.me/+o4L5wq8P-pNlMWZi',
      advent='https://t.me/EdhackMargo_bot?start=dl-1797488269d9f7196ec71f',   # «Новогодний адвент-календарь»
      igry5='https://t.me/EdhackMargo_bot?start=dl-1797488221580',   # «5 игр на последние уроки»
      komandy='https://t.me/EdhackMargo_bot?start=dl-1798723569391',   # «Работа в командах на уроке», диплинк метки тикток_таплинк_сингапур_команды
      neuroom=True,   # плашка «химия и биология»
      practicum=False,   # практикум закончился, плашку убрали
      blackfriday=False,   # Чёрная пятница закончилась, плашку убрали
      guidepromo='https://edugamechanger-lab.github.io/vecher-s-nulya/',   # «Нейросети с нуля», пошаговый план (только TikTok)
      videopromo=False,   # плашку «10 идей» через бота заменили карточкой YouTube (topvideos)
      topvideos=[TOP_10_TASKS, TOP_TEST_8MIN],   # вместо монстрика: карточки видео сверху (только TikTok)
      cards=LESSON_CARDS + ['gonka'],
      hidden=[],
      tg={'detective':'https://t.me/+4XKcWlmjE700ZjU6',
          'five':'https://t.me/+Kjfa4eD-g3lhNGYy',
          'millionaire':'https://t.me/+39jDPG0P2fg1YmMy',
          'imaginarium':'https://t.me/+GPFJBLITlRo2NjUy'}),
  'insta': dict(repo='taplink-instagram',
      monster='https://t.me/EdhackMargo_bot?start=dl-1792932694453',
      channel='https://t.me/+7sPl4z8dBiw2YTVi',
      advent='https://t.me/EdhackMargo_bot?start=dl-1797488269d9f7196ec71f',   # «Новогодний адвент-календарь»
      igry5='https://t.me/EdhackMargo_bot?start=dl-1797488221580',   # «5 игр на последние уроки»
      komandy=False,   # «Работа в командах»: в Instagram плашку не ставим
      neuroom=False,
      practicum=False,   # практикум закончился, плашку убрали
      blackfriday=False,   # Чёрная пятница закончилась, плашку убрали
      videopromo=False,   # «4 вещи за новую четверть»: ссылки для Instagram пока нет
      cards=LESSON_CARDS,
      hidden=[],
      tg={'five':'https://t.me/+b4uRO8E9KEBkODky',
          'imaginarium':'https://t.me/+GFF_1wtA4MVjYzgy',
          'millionaire':'https://t.me/+1Nvd-bykiX4wMzky',
          'detective':'https://t.me/+eUrjpwzRdyRlZTMy'}),
  'youtube': dict(repo='taplink-youtube',
      monster='https://t.me/EdhackMargo_bot?start=dl-1792925569736e9f5ed524',
      channel='https://t.me/+hYBj5MtyjL0zMjMy',
      advent='https://t.me/EdhackMargo_bot?start=dl-1797488269d9f7196ec71f',   # «Новогодний адвент-календарь»
      igry5='https://t.me/EdhackMargo_bot?start=dl-1797488221580',   # «5 игр на последние уроки»
      komandy='https://t.me/EdhackMargo_bot?start=dl-1798723658267',   # «Работа в командах на уроке», диплинк метки ютуб_таплинк_сингапур_команды
      neuroom=True,   # плашка «химия и биология»
      practicum=False,   # практикум закончился, плашку убрали
      blackfriday=False,   # Чёрная пятница закончилась, плашку убрали
      videopromo='https://t.me/EdhackMargo_bot?start=dl-1795702801812',   # «Как использовать ИИ учителю. 10 идей»
      cards=LESSON_CARDS + ['gonka'],
      hidden=[],
      tg={'imaginarium':'https://t.me/+yrpe1eRi3tw4NjIy',
          'five':'https://t.me/+82FbQioWJJQ0NjUy',
          'millionaire':'https://t.me/+qPRs5BzBELkyYmZi',
          'detective':'https://t.me/+-5Xo3smHAx44OWJi'}),
}

EXTRA_CSS = '''
.card-imag .icon{background:#ffeef5;color:#c2557f}
.card-imag .tag{color:#c2557f}
.card-million .icon{background:#e9efff;color:#5e78c3}
.card-million .tag{color:#5e78c3}
.card-five .icon{background:#e6f7f1;color:#368b7b}
.card-five .tag{color:#368b7b}
.card-gonka .icon{background:#fff3e0;color:#E57F3C}
.card-gonka .tag{color:#E57F3C}
.card-halloween .icon{background:#fff0e3;color:#c0611f}
.card-halloween .tag{color:#c0611f}
'''

def card_html(key, src, tg):
    c = CARDS[key]
    href = c['page'] + '?from=' + src if 'page' in c else tg.get(key) or PLATFORMS['insta']['tg'][key]
    return f'''<!-- {c['title']} -->
        <a class="card {c['cls']}" href="{href}" target="_blank" rel="noopener noreferrer">
          <span class="icon" aria-hidden="true"><svg viewBox="0 0 28 28">{c['icon']}</svg></span>
          <div class="copy">
            <div class="tag">{c['tag']}</div>
            <div class="title">{c['title']}</div>
            <div class="desc">{c['desc']}</div>
          </div>
          <span class="arrow" aria-hidden="true">↗</span>
        </a>'''

import time
BUILD_ID = time.strftime('%Y%m%d%H%M%S')

def build(src, out_dir):
    here = os.path.dirname(os.path.abspath(__file__))
    t = open(os.path.join(here, 'template.html'), encoding='utf-8').read()
    table = open(os.path.join(here, 'table.html'), encoding='utf-8').read()
    vt = open(os.path.join(here, 'video.html'), encoding='utf-8').read()
    chem = open(os.path.join(here, 'chem.html'), encoding='utf-8').read()
    bf = open(os.path.join(here, 'bf.html'), encoding='utf-8').read()
    vp = open(os.path.join(here, 'video-promo.html'), encoding='utf-8').read()
    gp = open(os.path.join(here, 'guide-promo.html'), encoding='utf-8').read()
    adv = open(os.path.join(here, 'advent.html'), encoding='utf-8').read()
    ig5 = open(os.path.join(here, 'igry5.html'), encoding='utf-8').read()
    kom = open(os.path.join(here, 'komandy.html'), encoding='utf-8').read()
    P = PLATFORMS[src]
    mon = open(os.path.join(here, 'monster.html'), encoding='utf-8').read()
    pr = open(os.path.join(here, 'practicum.html'), encoding='utf-8').read().replace(
        '{{PRACTICUM_URL}}', P.get('practicum') or '')
    bf_block = bf.replace('{{BF_URL}}', P.get('blackfriday') or '') if P.get('blackfriday') else ''
    gp_block = gp.replace('{{GUIDEPROMO_URL}}', P.get('guidepromo') or '') if P.get('guidepromo') else ''
    vp_block = vp.replace('{{VIDEOPROMO_URL}}', P.get('videopromo') or '') if P.get('videopromo') else ''
    adv_block = adv.replace('{{ADVENT_URL}}', P.get('advent') or '') if P.get('advent') else ''
    ig5_block = ig5.replace('{{IGRY5_URL}}', P.get('igry5') or '') if P.get('igry5') else ''
    kom_block = kom.replace('{{KOMANDY_URL}}', P.get('komandy') or '') if P.get('komandy') else ''
    def vcard(x, cls=''):
        return (vt.replace('{{VIDEO_URL}}', 'https://youtu.be/' + x['id']).replace('{{VIDEO_ID}}', x['id'])
                  .replace('{{V_TAG}}', x['tag']).replace('{{V_TITLE}}', NB(x['title'])).replace('{{V_DESC}}', NB(x['desc']))
                  .replace('class="video"', 'class="video video-top"') if cls else
                vt.replace('{{VIDEO_URL}}', 'https://youtu.be/' + x['id']).replace('{{VIDEO_ID}}', x['id'])
                  .replace('{{V_TAG}}', x['tag']).replace('{{V_TITLE}}', NB(x['title'])).replace('{{V_DESC}}', NB(x['desc'])))
    if P.get('topvideos'):
        hero = ''.join(vcard(x, 'top') for x in P['topvideos'])
    else:
        hero = mon.replace('{{MONSTER}}', P['monster'])
    P = PLATFORMS[src]
    shown, hidden = [], []
    for k in P['cards']:
        if 'page' not in CARDS[k] and k not in P['tg']:
            if k not in PLATFORMS['insta']['tg']:
                sys.exit(f'{src}: нет TG-ссылки для карточки {k}')
            print(f'  ! {src}: для «{CARDS[k]["title"]}» нет своей ссылки, временно стоит ссылка Instagram')
        h = card_html(k, src, P['tg'])
        if k in P['hidden']:
            hidden.append('        <!-- ВЫКЛЮЧЕНО:\n        ' + h.replace('<!--', '').replace('-->', '') + '\n        -->')
        else:
            shown.append('        ' + h)
    nav = ('<nav class="links" aria-label="Материалы для учителя">\n\n'
           + '\n\n'.join(shown) + ('\n\n' + '\n'.join(hidden) if hidden else '')
           + '\n\n      </nav>')
    html = (t.replace('{{CARDS}}', nav)
             .replace('{{KOMANDY}}', kom_block)
             .replace('{{ADVENT}}', adv_block)
             .replace('{{IGRY5}}', ig5_block)
             .replace('{{BLACKFRIDAY}}', bf_block)
             .replace('{{GUIDEPROMO}}', gp_block)
             .replace('{{VIDEOPROMO}}', vp_block)
             .replace('{{HERO}}', hero)
             .replace('{{CHANNEL}}', P['channel'])
             .replace('{{BUILD}}', BUILD_ID)
             .replace('{{PRACTICUM}}', pr if P.get('practicum') else '')
             .replace('{{VIDEO}}', ''.join(vt.replace('{{VIDEO_URL}}', 'https://youtu.be/' + x['id']).replace('{{VIDEO_ID}}', x['id'])
                      .replace('{{V_TAG}}', x['tag']).replace('{{V_TITLE}}', NB(x['title'])).replace('{{V_DESC}}', NB(x['desc'])) for x in VIDEOS))
             .replace('{{NEUROOM}}', table + (chem if P['neuroom'] else ''))
             .replace('/* ---------- TELEGRAM ---------- */', EXTRA_CSS.strip() + '\n\n/* ---------- TELEGRAM ---------- */', 1))
    assert '{{' not in html
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, 'index.html'), 'w', encoding='utf-8').write(html)
    return len(shown)

if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else '/home/claude'
    for src, P in PLATFORMS.items():
        n = build(src, os.path.join(root, P['repo']))
        print(f'{src}: {n} карточек -> {P["repo"]}/index.html')
