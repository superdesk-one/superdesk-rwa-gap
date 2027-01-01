<div align="center">

<a href="https://www.tradingview.com/script/thBpaha2-Superdesk-RWA-Gap/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png"><img alt="Токен дешевле настоящего актива? Superdesk RWA Gap, бесплатный индикатор для TradingView" src="assets/banner-light.png" width="100%"></picture></a>

# Superdesk RWA Gap

Одна и та же акция, унция золота или баррель нефти торгуется перпом или токеном больше чем на 10 криптобиржах.<br>Индикатор находит эти рынки и показывает, насколько каждый отличается от настоящей цены.

### [▶ Поставить на свой график в TradingView](https://www.tradingview.com/script/thBpaha2-Superdesk-RWA-Gap/)

Бесплатно, код открыт. Нужен только аккаунт TradingView.

![Pine Script v6](https://img.shields.io/badge/Pine_Script-v6-04724A)
![Лицензия MPL 2.0](https://img.shields.io/badge/license-MPL_2.0-04724A)
[![TradingView](https://img.shields.io/badge/TradingView-Superdesk-04724A)](https://www.tradingview.com/u/Superdesk/)

[Что видно](#что-видно) · [Как поставить](#как-поставить) · [Можно ли заработать на разрыве](#можно-ли-заработать-на-разрыве) · [English](README.md) · [Superdesk](https://superdesk.one/ru/?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap)

<a href="https://www.saashub.com/superdesk-one?utm_source=badge&utm_campaign=badge&utm_content=superdesk-one&badge_variant=color&badge_kind=approved" target="_blank"><img src="https://cdn-b.saashub.com/img/badges/approved-color.png?v=1" alt="Superdesk.one badge" width="150" style="max-width: 150px;"/></a>
[![Measured by Faceabot](https://faceabot.com/badge/one.superdesk/superdesk-mcp.svg)](https://faceabot.com/tools/one.superdesk/superdesk-mcp)
[![contextdog status](https://contextdog.com/badge/one.superdesk/superdesk-mcp.svg)](https://contextdog.com/s/one.superdesk/superdesk-mcp)
[![Listed on SkillsLLM](https://skillsllm.com/badges/listed.svg?slug=superdesk)](https://skillsllm.com/skill/superdesk)
[![SkillsLLM Automated Security Scan](https://skillsllm.com/badges/security.svg?slug=superdesk)](https://skillsllm.com/skill/superdesk)

</div>

## Что видно

![Superdesk RWA Gap на золоте: 12 рынков в таблице и разрыв каждого с настоящей ценой](assets/chart-gold.png)

- **Ноль** это настоящая цена. +1 значит, что рынок дороже на 1%.
- **Серая полоса:** от самого низкого разрыва до самого высокого. **Зелёная линия:** середина. **Красная:** рынок, который открыт у вас.
- **Серый фон:** настоящая биржа закрыта, сравнение идёт с её последней ценой.
- **Таблица:** цена, разрыв сейчас, обычный разрыв и число свечей в расчёте. Первым стоит рынок, который обычно ближе всех.

То же на NVIDIA: акция ночью спит, а перпы торгуются.

![Superdesk RWA Gap на NVIDIA: перпы и токены против акции](assets/chart-nvda.png)

## Чем удобнее двух графиков

- До 16 рынков по одному тикеру: `NVDAUSDC.P`, `NVDAXUSD` и `NVDA` ведут к одной акции.
- Настоящая цена учитывает торги до открытия и после закрытия.
- USDT переводится в доллары.
- Старая цена не сравнивается со свежей.
- Работает с акциями США, фондами, золотом, серебром, нефтью, индексами и компаниями до выхода на биржу.

## Как поставить

**С TradingView, 1 клик.** Откройте [страницу скрипта](https://www.tradingview.com/script/thBpaha2-Superdesk-RWA-Gap/) и нажмите «Use on chart».

**Из кода.**
1. Скопируйте текст файла [`superdesk-rwa-gap.pine`](superdesk-rwa-gap.pine).
2. В TradingView откройте график, затем редактор Pine.
3. Вставьте текст в новый скрипт и нажмите «Add to chart».

График: 30 минут или меньше.

## Можно ли заработать на разрыве

Проверили простую сделку: цены 2 контрактов на один актив разошлись больше чем на 0,4%, покупаем дешёвый, шортим дорогой, закрываем, когда сошлись. 19 акций США и золото, 5 бирж, свечи 15 минут, 52 дня (с 8.11 по 30.12.2026), по 5 000 $ на сторону, без плеча, после расходов.

| Исполнение | Прибыльных | Итог |
|---|---|---|
| по цене на экране в момент разрыва | 136 из 142 (96%) | +1 821 $ |
| на следующей свече | 39 из 142 (27%) | −750 $ |

Вручную не получится. Разрывы больше 1% были 2 раза за 52 дня, оба в минуту закрытия Нью-Йорка 27 ноября: на Micron вышло +43 $. Полезнее смотреть на фандинг: лонг на 10 000 $ в контракте Nvidia заплатил за это время 139 $ на trade.xyz, у токена фандинга нет.

Расчёт, оговорки и команды для запуска описаны в [английской версии](README.md), все сделки лежат в [`study/signals.csv`](study/signals.csv).

## Что ещё есть в Superdesk

Индикатор отвечает на 1 вопрос на 1 графике. [Superdesk](https://superdesk.one/ru/?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap) показывает весь рынок на одном экране, прямо в браузере, на 14 языках.

- **[Таблица «Акции и RWA»](https://superdesk.one/ru/tokenized-stocks/?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap)**: все токены и перпы компании рядом с ценой настоящей акции. Больше 370 компаний, фондов и сырьевых товаров.
- **[22 радара](https://superdesk.one/ru/radar/screener/?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap)** по монетам, 5 из них и по акциям, ETF и сырью: всплески объёма, ликвидации, открытый интерес, разлоки.
- **Терминал, в разработке.** Одно окно для торговли на нескольких биржах, CEX и DEX. [Создайте аккаунт](https://superdesk.one/ru/join?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap): на время беты Pro стоит 0 $, карта не нужна.
- **Для ИИ-агентов:** [бесплатные навыки для Claude](https://github.com/superdesk-one/superdesk-skills) и [сервер MCP](https://github.com/superdesk-one/superdesk#for-ai-agents), только чтение.

### 🤖 Мы делаем и торговых ботов

Первые уже на странице: результат по дням, и хорошие дни, и плохие. Позже там откроется маркетплейс ботов.

**[Посмотреть ботов →](https://superdesk.one/ru/bots/?utm_source=github&utm_medium=readme&utm_campaign=rwa-gap)**

### Второй индикатор

**[Funding Cost](https://github.com/superdesk-one/superdesk-funding-cost/blob/main/README.ru.md):** сколько стоит держать перп, в долларах, за 7 и 30 дней.

## Лицензия

Код на Pine открыт по [Mozilla Public License 2.0](LICENSE): можно пользоваться и менять, если сохранить пометку и открыть свои правки этих файлов. Название Superdesk, логотип, космонавт и картинки наши: показывайте их со ссылкой на эту страницу.

TradingView и биржи принадлежат их владельцам, мы с ними не связаны. Это инструмент, чтобы читать рынок, а не инвестиционный совет.

Нашли ошибку? [Напишите нам](../../issues): тикер, таймфрейм и что вы ожидали увидеть.
