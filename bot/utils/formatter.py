def format_news_item(item: dict) -> str:
    return f"<b>{item.get('title')}</b>\n\n{item.get('summary')}"