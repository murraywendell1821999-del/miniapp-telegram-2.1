import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import './App.css';

const API = '/api/chat';

const BOTS = [
  { id: 'astral', name: 'Астраль', initials: 'А', color: '#6b5ce7', lastMsg: 'Скажи, что на душе?', time: 'сейчас', unread: 0, age: 28, profession: 'арт-терапевт' },
  { id: 'artyom', name: 'Артём', initials: 'А', color: '#c45c5c', lastMsg: 'Давай просто поболтаем...', time: '5 мин', unread: 2, age: 34, profession: 'музыкант' },
  { id: 'kirill', name: 'Кирилл', initials: 'К', color: '#4a9e9e', lastMsg: 'Сегодня готовил что-то особенное', time: '15 мин', unread: 1, age: 31, profession: 'повар' },
  { id: 'denis', name: 'Денис', initials: 'Д', color: '#c48a3a', lastMsg: 'Иногда просто нужно начать', time: '1 час', unread: 0, age: 36, profession: 'бывший атлет' },
  { id: 'margaret', name: 'Маргарита', initials: 'М', color: '#4a7ec4', lastMsg: 'Хорошие вопросы — это уже половина ответа', time: '3 часа', unread: 3, age: 40, profession: 'лингвист' },
  { id: 'venus', name: 'Венера', initials: 'В', color: '#5a9e5a', lastMsg: 'Не знаешь что сказать — просто молчи', time: 'вчера', unread: 5, age: 30, profession: 'фотограф' },
];

const SHOP_ITEMS = [
  { id: 1, name: 'Горячий чай', desc: 'Подарить тепло тому, кому холодно', price: 15, icon: '☕', tag: '' },
  { id: 2, name: 'Виниловый диск', desc: 'Поможет открыть что-то новое', price: 45, icon: '◉', tag: '' },
  { id: 3, name: 'Письмо', desc: 'Тёплое послание без повода', price: 30, icon: '✉', tag: '' },
  { id: 4, name: 'Утренний кофе', desc: 'Начало дня с улыбкой', price: 25, icon: '▣', tag: 'ХИТ' },
  { id: 5, name: 'Фотография', desc: 'Момент, который останется', price: 20, icon: '▤', tag: '' },
  { id: 6, name: 'Случайный подарок', desc: 'Не знаешь что — но обрадует', price: 50, icon: '◈', tag: 'ТАЙН' },
];

export default function App() {
  const [screen, setScreen] = useState('home');
  const [selectedChat, setSelectedChat] = useState(null);
  const [messages, setMessages] = useState([]);
  const [text, setText] = useState('');
  const [loading, setLoading] = useState(false);
  const [balance, setBalance] = useState(1250);
  const [inventory, setInventory] = useState([]);
  const [notification, setNotification] = useState(null);
  const [botTemps, setBotTemps] = useState({});
  const [chatCategory, setChatCategory] = useState('all');
  const [shopCategory, setShopCategory] = useState('all');
  const endRef = useRef(null);
  const tg = typeof window !== 'undefined' ? window.Telegram?.WebApp : null;

  useEffect(() => {
    if (tg) {
      tg.ready();
      tg.expand();
      const theme = tg.themeParams;
      if (theme.bg_color) document.documentElement.style.setProperty('--bg', theme.bg_color);
      if (theme.text_color) document.documentElement.style.setProperty('--text', theme.text_color);
      if (theme.hint_color) document.documentElement.style.setProperty('--hint', theme.text_color);
      if (theme.link_color) document.documentElement.style.setProperty('--link', theme.text_color);
      if (theme.btn_color) document.documentElement.style.setProperty('--btn', theme.text_color);
      if (theme.btn_text_color) document.documentElement.style.setProperty('--btn-text', theme.text_color);
      if (theme.secondary_bg) document.documentElement.style.setProperty('--sec-bg', theme.secondary_bg);
    }
  }, [tg]);

  useEffect(() => {
    if (screen === 'home') {
      setMessages([]);
      setText('');
    }
  }, [screen]);

  useEffect(() => {
    endRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  useEffect(() => {
    if (notification) {
      const t = setTimeout(() => setNotification(null), 2500);
      return () => clearTimeout(t);
    }
  }, [notification]);

  const showNotif = (msg) => setNotification(msg);

  const fetchBots = async () => {
    try {
      const res = await axios.get(`${API}/bots`);
      const temps = {};
      res.data.bots.forEach(b => { temps[b.id] = b.temp || 50; });
      setBotTemps(temps);
    } catch {}
  };

  useEffect(() => { fetchBots(); }, []);

  const openChat = (bot) => {
    setSelectedChat(bot);
    const greetings = {
      astral: 'Ты пришёл не случайно. Скажи, что на душе?',
      artyom: 'Давай просто поболтаем. У меня вечером было... расскажу.',
      kirill: 'Сейчас как раз варю. Садись, расскажи что нового.',
      denis: 'Привет. Если хочешь — можно просто помолчать рядом.',
      margaret: 'Здравствуй. Хорошие вопросы — это уже половина ответа.',
      venus: 'Не знаешь что сказать — просто молчи. Или начни с того, что не даёт покоя.',
    };
    setMessages([{ role: 'assistant', text: greetings[bot.id] || bot.greeting }]);
    setScreen('chat');
  };

  const send = async () => {
    const userText = text.trim();
    if (!userText || loading || !selectedChat) return;
    setText('');
    setMessages(prev => [...prev, { role: 'user', text: userText }]);
    setLoading(true);

    try {
      const res = await axios.post(`${API}/message`, { message: userText, bot_id: selectedChat.id });
      const reply = res.data.reply || res.data.message;
      setMessages(prev => [...prev, { role: 'assistant', text: reply }]);
      if (res.data.temp) {
        setBotTemps(prev => ({ ...prev, [selectedChat.id]: res.data.temp }));
      }
    } catch (e) {
      setMessages(prev => [...prev, { role: 'assistant', text: 'Что-то не так. Попробуй позже' }]);
    } finally {
      setLoading(false);
    }
  };

  const buyItem = async (item) => {
    if (inventory.includes(item.id)) {
      showNotif('Уже есть в коллекции');
      return;
    }
    if (balance < item.price) {
      showNotif('Недостаточно ◈');
      return;
    }
    try {
      const res = await axios.post(`${API}/shop/buy`, { item_id: item.id, bot_id: selectedChat?.id });
      if (res.data.ok) {
        setBalance(b => b - item.price);
        setInventory(inv => [...inv, item.id]);
        if (res.data.new_temp) {
          setBotTemps(prev => ({ ...prev, [selectedChat?.id]: res.data.new_temp }));
        }
        showNotif(`${item.name} отправлено ✓`);
      }
    } catch {
      setBalance(b => b - item.price);
      setInventory(inv => [...inv, item.id]);
      showNotif(`${item.name} отправлено ✓`);
    }
  };

  const tempColor = (temp) => {
    if (temp < 25) return '#5a6a7a';
    if (temp < 40) return '#6b7b8a';
    if (temp < 60) return '#8a9a8a';
    if (temp < 80) return '#b89a5a';
    return '#d4a843';
  };

  const tempLabel = (temp) => {
    if (temp < 20) return 'холодный';
    if (temp < 40) return 'сдержан';
    if (temp < 60) return 'нейтрален';
    if (temp < 80) return 'тёплый';
    return 'в духе';
  };

  const isPurchased = (id) => inventory.includes(id);

  const renderHome = () => (
    <div className="screen-home">
      <div className="home-header">
        <div className="header-top">
          <div className="avatar-main">
            <span className="avatar-icon">◈</span>
          </div>
          <div>
            <div className="greeting">Астраль</div>
            <div className="greeting-sub">Температура: {tempLabel(botTemps['astral'] || 35)} • {botTemps['astral'] || 35}°</div>
          </div>
        </div>
      </div>

      <div className="categories">
        <div className={`cat-chip ${chatCategory === 'all' ? 'active' : ''}`} onClick={() => setChatCategory('all')}>Все</div>
        <div className={`cat-chip ${chatCategory === 'close' ? 'active' : ''}`} onClick={() => setChatCategory('close')}>Ближайшие</div>
        <div className={`cat-chip ${chatCategory === 'warm' ? 'active' : ''}`} onClick={() => setChatCategory('warm')}>Тёплые</div>
        <div className={`cat-chip ${chatCategory === 'cold' ? 'active' : ''}`} onClick={() => setChatCategory('cold')}>Сдержанные</div>
      </div>

      <div className="chat-list-title">Личности</div>
      <div className="chat-list">
        {BOTS.filter(b => {
          if (chatCategory === 'all') return true;
          if (chatCategory === 'close') return (botTemps[b.id] || 50) < 40;
          if (chatCategory === 'warm') return (botTemps[b.id] || 50) > 60;
          if (chatCategory === 'cold') return (botTemps[b.id] || 50) < 50;
          return true;
        }).map((bot) => (
          <div key={bot.id} className="chat-item" onClick={() => openChat(bot)}>
            <div className="chat-avatar" style={{ background: bot.color }}>
              <span className="avatar-icon">{bot.initials}</span>
            </div>
            <div className="chat-info">
              <div className="chat-top">
                <div className="chat-name">{bot.name}</div>
                <div className="temp-indicator" style={{ color: tempColor(botTemps[bot.id] || 50) }}>
                  ● {tempLabel(botTemps[bot.id] || 50)}
                </div>
              </div>
              <div className="chat-bottom">
                <div className="chat-last">{bot.lastMsg}</div>
                <div className="chat-age">{bot.age} лет</div>
              </div>
            </div>
          </div>
        ))}
      </div>

      <div className="quick-actions">
        <div className="action-card" onClick={() => { setScreen('shop'); selectedChat && setShopSelectedBot(selectedChat); }}>
          <div className="action-icon">◈</div>
          <div className="action-label">Магазин</div>
        </div>
        <div className="action-card" onClick={() => setScreen('profile')}>
          <div className="action-icon">⚙</div>
          <div className="action-label">Профиль</div>
        </div>
      </div>
    </div>
  );

  const renderChat = () => {
    const temp = botTemps[selectedChat?.id] || selectedChat?.default_temp || 50;
    return (
      <div className="screen-chat">
        <div className="chat-header-bar">
          <div className="back-btn" onClick={() => setScreen('home')}>←</div>
          <div className="chat-header-info">
            <div className="chat-header-avatar" style={{ background: selectedChat?.color }}>
              <span>{selectedChat?.initials}</span>
            </div>
            <div>
              <div className="chat-header-name">{selectedChat?.name}</div>
              <div className="chat-header-status">{tempLabel(temp)} • {temp}°</div>
            </div>
          </div>
        </div>

        <div className="messages">
          {messages.map((m, i) => (
            <div key={i} className={`msg ${m.role === 'user' ? 'user' : 'bot'}`}>
              {m.text}
            </div>
          ))}
          {loading && (
            <div className="msg bot loading-msg">
              <div className="typing-dots">
                <span></span><span></span><span></span>
              </div>
            </div>
          )}
          <div ref={endRef} />
        </div>

        <form className="input-row" onSubmit={e => { e.preventDefault(); send(); }}>
          <input
            value={text}
            onChange={e => setText(e.target.value)}
            placeholder="Написать..."
            className="input"
          />
          <button type="submit" className="send-btn" disabled={loading || !text.trim()}>
            {loading ? '' : '→'}
          </button>
        </form>
      </div>
    );
  };

  const [shopSelectedBot, setShopSelectedBot] = useState(null);

  const renderShop = () => (
    <div className="screen-shop">
      <div className="shop-header-bar">
        <div className="back-btn" onClick={() => setScreen('home')}>←</div>
        <div className="shop-title">Магазин</div>
        <div className="shop-balance">{balance.toLocaleString()} ◈</div>
      </div>

      {shopSelectedBot && (
        <div className="shop-bot-selector">
          <span>Отправляю для:</span>
          <div className="shop-bot-chip" style={{ background: shopSelectedBot?.color }}>
            <span>{shopSelectedBot?.initials}</span> {shopSelectedBot?.name}
          </div>
          <div className="shop-bot-temp">
            Настроение: {tempLabel(botTemps[shopSelectedBot?.id] || 50)} • {botTemps[shopSelectedBot?.id] || 50}°
          </div>
        </div>
      )}

      <div className="shop-grid">
        {SHOP_ITEMS.map(item => {
          const owned = isPurchased(item.id);
          return (
            <div key={item.id} className="shop-item">
              {item.tag && <div className="shop-tag">{item.tag}</div>}
              <div className="shop-item-icon">{item.icon}</div>
              <div className="shop-item-name">{item.name}</div>
              <div className="shop-item-desc">{item.desc}</div>
              <div className="shop-item-price">{owned ? '✓' : `${item.price} ◈`}</div>
              <button
                className="shop-buy-btn"
                onClick={() => buyItem(item)}
                disabled={owned || balance < item.price}
              >
                {owned ? 'Куплено' : 'Отправить'}
              </button>
            </div>
          );
        })}
      </div>
    </div>
  );

  const renderProfile = () => (
    <div className="screen-profile">
      <div className="profile-header-bar">
        <div className="back-btn" onClick={() => setScreen('home')}>←</div>
        <div className="profile-title">Профиль</div>
        <div></div>
      </div>

      <div className="profile-card">
        <div className="profile-avatar-big">
          <span className="avatar-icon">◈</span>
        </div>
        <div className="profile-name">Артем</div>
        <div className="profile-handle">одиночество — это не приговор</div>
      </div>

      <div className="profile-stats">
        <div className="stat">
          <div className="stat-val">1250</div>
          <div className="stat-lbl">Баланс ◈</div>
        </div>
        <div className="stat">
          <div className="stat-val">{inventory.length}</div>
          <div className="stat-lbl">Подарков</div>
        </div>
        <div className="stat">
          <div className="stat-val">{BOTS.length}</div>
          <div className="stat-lbl">Личностей</div>
        </div>
      </div>

      <div className="profile-section">
        <div className="profile-item" onClick={() => { setScreen('shop'); }}>◈ Магазин — {inventory.length} покупок</div>
        <div className="profile-item">Тема оформления</div>
        <div className="profile-item">Уведомления</div>
        <div className="profile-item">Приватность</div>
      </div>

      <div className="profile-section">
        <div className="profile-item profile-item-dark">Выйти</div>
      </div>
    </div>
  );

  return (
    <div className="app-shell">
      {screen === 'home' && renderHome()}
      {screen === 'chat' && renderChat()}
      {screen === 'shop' && renderShop()}
      {screen === 'profile' && renderProfile()}

      {notification && (
        <div className="notification-toast">
          {notification}
        </div>
      )}
    </div>
  );
}
