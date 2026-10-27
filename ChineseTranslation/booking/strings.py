"""Every piece of text the booking layer shows to the agent, in one place.

Each entry is (English, Chinese). English is written first; the Chinese is its translation.
For the search results of step 2 the Chinese text is the wording the original tools already
use, character for character, so that the agent sees the same format as before.

The benchmark runs in Chinese for now. Set the environment variable BOOKING_LANG=en (or pass
lang="en") to get the English text. Names coming from the data (cities, stations, airlines,
hotel names, seat classes, hotel categories) are not translated here: they are shown as
stored in the inventory database.
"""
import os

DEFAULT_LANG = "zh"

STRINGS = {
    # ---- flight search -------------------------------------------------------------------
    "flight.none": (
        "{date} {origin}→{dest}: no flights found.",
        "{date} {origin}→{dest}: 未查询到航班信息."),
    "flight.header": (
        "{date} {origin}→{dest}, {n} flights{before} ({sort}):",
        "{date} {origin}→{dest}, 共{n}个航班{before}({sort}):"),
    "flight.before_filter": (
        " ({m} before filtering)",
        "(筛选前{m}个)"),
    "flight.no_match": (
        "{date} {origin}→{dest}: {m} flights, but none match the filters ({filters}). Try wider filters.",
        "{date} {origin}→{dest}: 共{m}个航班, 但在筛选条件({filters})下无匹配结果, 建议放宽筛选范围."),
    "flight.item": (
        "{i}. {number} ({airline}), departs {dep}, arrives {arr}, {origin}→{dest}, "
        "about {hours}h {minutes}min. {aircraft} ({size}), from ¥{price} ({fare})",
        "{i}. {number}({airline}), {dep}出发-{arr}到达, {origin}→{dest}, "
        "约{hours}小时{minutes}分钟. {aircraft}({size}), ¥{price}起({fare})"),
    "flight.more": (
        "(Showing the first {shown} of {n}. Use the filter parameters to narrow the search.)",
        "(仅展示前{shown}条, 共{n}条. 建议通过筛选参数缩小范围.)"),
    "flight.sort.depart_time": ("sorted by departure time, earliest first", "已按出发时间从早到晚排序"),
    "flight.sort.price": ("sorted by price, lowest first", "已按价格从低到高排序"),
    "flight.sort.duration": ("sorted by flight time, shortest first", "已按飞行时长从短到长排序"),
    "flight.filter.airport": ('airport contains "{value}"', '机场含"{value}"'),
    "flight.filter.earliest": ("departing from {value}", "最早出发{value}"),
    "flight.filter.latest": ("departing by {value}", "最晚出发{value}"),
    "flight.filter.join": (", ", ", "),

    # ---- train search --------------------------------------------------------------------
    "train.none": (
        "{date} {origin} → {dest}: no trains found.",
        "{date} {origin} → {dest}：未查询到火车车次信息。"),
    "train.header": (
        "{date} {origin} → {dest}, {m} trains{after} ({sort}):",
        "{date} {origin} → {dest}，共{m}趟车次{after}（{sort}）："),
    "train.after_filter": (
        ", {n} after filtering",
        "，筛选后{n}趟"),
    "train.no_match": (
        "{date} {origin} → {dest}: {m} trains, but none match the filters ({filters}). Try wider filters.",
        "{date} {origin} → {dest}：共{m}趟车次，但在筛选条件（{filters}）下无匹配结果，建议放宽筛选范围。"),
    "train.item": (
        "{i}. {number} ({kind}), {dep} {origin} → {arr} {dest}, about {duration}. ({seats})",
        "{i}. {number}（{kind}），{dep} {origin} → {arr} {dest}，约{duration}。（{seats}）"),
    "train.duration.long": ("{hours}h {minutes}min", "{hours}时{minutes}分"),
    "train.duration.short": ("{minutes}min", "{minutes}分"),
    "train.seat": ("{seat_class} ¥{price}", "{seat_class}{price}元"),
    "train.seat.join": (" / ", "／"),
    "train.more": (
        "(Many results; showing the first {shown}. Give a departure time window to narrow the search.)",
        "（结果较多，仅展示前{shown}条。如需缩小范围，可指定出发时间区间筛选。）"),
    "train.filters": ("Filters: {filters}.", "筛选条件：{filters}。"),
    "train.sort.depart_time": ("sorted by departure time, earliest first", "已按出发时间从早到晚排序"),
    "train.sort.depart_time_desc": ("sorted by departure time, latest first", "已按出发时间从晚到早排序"),
    "train.sort.price": ("sorted by price, lowest first", "已按价格从低到高排序"),
    "train.sort.duration": ("sorted by travel time, shortest first", "已按耗时从短到长排序"),
    "train.filter.high_speed": ("high-speed (G) only", "仅高铁"),
    "train.filter.high_speed_and_emu": ("high-speed, EMU and intercity (G/D/C)", "高铁/动车/城际"),
    "train.filter.regular": ("regular trains only", "仅普速"),
    "train.filter.earliest": ("departing from {value}", "最早出发 {value}"),
    "train.filter.latest": ("departing by {value}", "最晚出发 {value}"),
    "train.filter.join": (", ", "，"),

    # ---- hotel search (search_poi with a lodging keyword) ---------------------------------
    "hotel.head": (
        'Search "{keywords}" in "{city}"',
        "搜索「{keywords}」，在「{city}」"),
    "hotel.head.region": (', district "{region}"', "，区域「{region}」"),
    "hotel.head.location": (', near "{location}"', "，位置「{location}」"),
    "hotel.head.radius": (", within {radius}km", "，半径{radius}km"),
    "hotel.head.sort": (", {sort}", "，{sort}"),
    "hotel.head.price_range": (" (¥{low}-¥{high})", "（¥{low}-¥{high}）"),
    "hotel.head.price_max": (" (up to ¥{high})", "（¥{high}以内）"),
    "hotel.head.price_min": (" (¥{low} and above)", "（¥{low}以上）"),
    "hotel.header": (
        "{head}, {n} results{price}, page {page}:",
        "{head}，共 {n} 条结果{price}，第 {page} 页："),
    "hotel.none": (
        "{head}: no results found. Try another keyword or a wider search.",
        "{head}：未找到相关结果。建议换个关键词或扩大搜索范围。"),
    "hotel.none_in_price": (
        "{head}{price}: no results in this price range. Try a wider price range or another keyword.",
        "{head}{price}：未找到符合价格条件的结果。建议放宽价格范围或换个关键词。"),
    "hotel.location_unknown": (
        'Could not recognise the location "{location}". Pass its coordinates (longitude,latitude) instead.',
        "无法识别位置 '{location}'，请直接传入 location 坐标（经度,纬度）。"),
    "hotel.sort.relevance": ("sorted by relevance", "按相关性排序"),
    "hotel.sort.distance": ("sorted by distance", "按距离排序"),
    "hotel.sort.rating": ("sorted by rating", "按评分排序"),
    "hotel.sort.price_low": ("sorted by price, lowest first", "按价格从低到高排序"),
    "hotel.sort.price_high": ("sorted by price, highest first", "按价格从高到低排序"),
    "hotel.item.name": ("{i}. {name}", "{i}. {name}"),
    "hotel.item.where.join": ("  |  ", "  |  "),
    "hotel.item.category": ("Category: {category}", "类别：{category}"),
    "hotel.item.rating": ("rating {rating}", "评分{rating}"),
    "hotel.item.reviews": (" ({reviews} reviews)", "({reviews}条评论)"),
    "hotel.item.lowest": ("from ¥{price}", "最低¥{price}"),
    "hotel.item.average": ("average ¥{price}", "均价¥{price}"),
    "hotel.item.field.join": (" | ", " | "),
    "hotel.item.features": ("Features: {features}", "特色: {features}"),
    "hotel.item.snippets": ("Reviews: {snippets}", "短评: {snippets}"),
    "hotel.item.coordinates": (
        "Coordinates: {lon},{lat}  |  POI ID: {place_id}",
        "坐标: {lon},{lat}  |  POI ID: {place_id}"),
    "hotel.more": (
        "(Showing the first {shown}. Ask for the next page to see more.)",
        "（仅展示前 {shown} 条，可翻页查看更多。）"),
    "hotel.hint": (
        "Hint: use get_poi_detail for details; the coordinates above can be passed to plan_route.",
        "提示: 如需详情请使用 get_poi_detail；可直接使用上述坐标调用 plan_route 规划路线。"),
}


def language(lang=None):
    """The language to use: the one given, else BOOKING_LANG, else Chinese."""
    lang = (lang or os.environ.get("BOOKING_LANG") or DEFAULT_LANG).lower()
    if lang not in ("en", "zh"):
        raise ValueError(f"Unknown booking layer language: {lang!r} (use 'en' or 'zh')")
    return lang


def text(key, lang, **values):
    """The text for one key in one language, with its placeholders filled in."""
    english, chinese = STRINGS[key]
    template = english if lang == "en" else chinese
    return template.format(**values) if values else template
