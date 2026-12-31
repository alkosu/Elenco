# Elenco в Google Play (TWA)

Android-приложение Elenco — это Trusted Web Activity: оболочка, которая открывает `https://alkosu.github.io/Elenco/app/` в Chrome без адресной строки. Код приложения остаётся один — сайт на GitHub Pages. Обновления сайта сразу видны и в Android-приложении, новую сборку в Play нужно выпускать только при изменении иконки, названия, пакета или версии Android-обёртки.

Что уже готово в репозитории:

| Что | Где |
|---|---|
| PWA: манифест, иконки, service worker (работа без сети) | `app/manifest.webmanifest`, `app/icons/`, `app/sw.js` |
| Настройки сборки для Bubblewrap | `tools/android/twa-manifest.json` |
| Шаблон Digital Asset Links | `tools/android/assetlinks.template.json` |
| Тексты для страницы в Play на трёх языках, ответы для Data safety | `tools/android/store-listing.md` |
| Скриншоты и feature graphic | генераторы `tools/store/shots.py`, `tools/store/compose.py` |
| Иконки | генератор `tools/make_icons.py` |

Имя пакета: **`io.github.alkosu.elenco`**. После первой публикации его нельзя поменять.

---

## Шаг 1. Собрать пакет `.aab`

Два способа, результат одинаковый. Проще первый.

### Вариант А: PWABuilder (в браузере, ничего не устанавливать)

1. Откройте https://www.pwabuilder.com, введите `https://alkosu.github.io/Elenco/app/`, нажмите Start.
2. Package for stores → Android → Generate Package. В настройках укажите:
   - Package ID: `io.github.alkosu.elenco`
   - App name / Launcher name: `Elenco`
   - Version: `1.0.0`, version code `1`
   - Start URL: `/Elenco/app/`
   - Theme / background / nav colour: `#141210`
   - Signing key: **Create new** (имя, организация — ваши данные).
3. Скачается архив. В нём: `.aab` (для Play), `.apk` (для проверки на своём телефоне), `signing.keystore` и `signing-key-info.txt` с паролями, `assetlinks.json`.

### Вариант Б: Bubblewrap (командная строка, нужны Node.js и JDK 17)

```bash
npm i -g @bubblewrap/cli
mkdir elenco-android && cd elenco-android
cp ../tools/android/twa-manifest.json .
bubblewrap init --manifest https://alkosu.github.io/Elenco/app/manifest.webmanifest   # проверит и дополнит настройки
bubblewrap build        # при первом запуске предложит создать ключ android.keystore и скачать Android SDK
```

Результат: `app-release-bundle.aab` и `app-release-signed.apk`.

**Ключ подписи (`.keystore`) и пароли сохраните в надёжном месте (менеджер паролей + резервная копия).** Без них нельзя выпускать обновления. В репозиторий их не класть — `tools/android/.gitignore` это запрещает.

## Шаг 2. Digital Asset Links — связь сайта и приложения

Без этого файла приложение откроется с адресной строкой Chrome вверху.

1. Возьмите `assetlinks.json` из архива PWABuilder или сделайте из `assetlinks.template.json`, подставив SHA-256 ключа:
   `keytool -list -v -keystore android.keystore -alias elenco` → строка `SHA256:`.
2. Файл должен открываться по адресу **`https://alkosu.github.io/.well-known/assetlinks.json`** — в корне домена, то есть в репозитории `alkosu/alkosu.github.io`, а не в Elenco.
3. Корневой сайт собирается Jekyll, а Jekyll пропускает папки с точкой. Сделайте одно из двух:
   - добавьте в `_config.yml` строку `include: [".well-known"]`, или
   - положите в корень пустой файл `.nojekyll` (если Jekyll там не нужен).
4. После загрузки в Play (шаг 4) Google перешифрует приложение своим ключом. Откройте Play Console → Тестирование и выпуск → Настройка → **Целостность приложения** → «Сертификат ключа подписи приложения» и **добавьте его SHA-256 вторым значением** в `assetlinks.json`. Иначе у установленного из Play приложения будет адресная строка.
5. Проверка: https://developers.google.com/digital-asset-links/tools/generator (домен `alkosu.github.io`, пакет `io.github.alkosu.elenco`, отпечаток).

## Шаг 3. Аккаунт разработчика

1. https://play.google.com/console → регистрация под alkosu.es@gmail.com, тип **Личный** (физлицо), разовый взнос, проверка личности документом.
2. Для нового личного аккаунта Google требует **закрытое тестирование: не меньше 12 тестировщиков, которые участвуют непрерывно 14 дней**, прежде чем можно подать заявку на публикацию для всех. Тестировщики устанавливают приложение из Play по ссылке теста. Труппа и знакомые подходят; попросите их не выходить из теста и иногда открывать приложение.

## Шаг 4. Страница приложения в Play Console

Создать приложение → название `Elenco`, язык по умолчанию English (United States), тип «Приложение», бесплатное.

Тексты, категория и ответы анкет — в `store-listing.md`. Графика:

| Что | Размер | Файл |
|---|---|---|
| Значок | 512×512 PNG | `app/icons/icon-512.png` |
| Feature graphic | 1024×500 | `feature-<язык>.png` (генерирует `tools/store/compose.py`) |
| Скриншоты телефона (2–8) | 1080×1920 | `phone-<язык>-1…5.png` |

Политика конфиденциальности: `https://alkosu.github.io/Elenco/privacy.html`.

## Шаг 5. Выпуск

1. Тестирование → **Закрытое тестирование** → создать трек, добавить список адресов тестировщиков (Google-аккаунты) → загрузить `.aab` → выпустить.
2. Отправить тестировщикам ссылку на тест. Ждать 14 дней.
3. Панель → «Подать заявку на доступ к рабочей версии» → ответить на вопросы о тестировании.
4. После одобрения: Рабочая версия → создать выпуск из того же `.aab`.

## Как пересобрать графику

```bash
python3 tools/make_icons.py app/icons            # иконки
python3 -m http.server 8765 &                    # из корня репозитория
python3 tools/store/shots.py /tmp/shots          # снимки экрана приложения (нужен Playwright)
python3 tools/store/compose.py /tmp/shots /tmp/store   # кадры с подписями и feature graphic
```

## Что важно не сломать

- Адрес приложения `/Elenco/app/` и имя пакета менять нельзя: на них завязаны assetlinks, Play и ссылки-приглашения труппы.
- `app/sw.js`: при серьёзных изменениях структуры поменяйте `VERSION` — старый кэш удалится у всех.
- Вход через Google в TWA работает как в Chrome, отдельная настройка OAuth не нужна. Домен `alkosu.github.io` уже есть в Authorized JavaScript origins.
