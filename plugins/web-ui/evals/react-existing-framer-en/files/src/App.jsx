import { useState } from "react";
import { AnimatePresence, motion } from "framer-motion";

const features = [
  { title: "Roasted to order", text: "Nothing sits in a warehouse." },
  { title: "Direct from farmers", text: "40 partner farms in Garut, Toraja and Gayo." },
  { title: "Ships same day", text: "Order before 2 pm." },
];
const faqs = [
  { q: "How fresh is it?", a: "Roasted after you order, shipped the same day." },
  { q: "Do you grind?", a: "Choose whole bean or one of four grind sizes." },
];

function Faq({ q, a }) {
  const [open, setOpen] = useState(false);
  return (
    <div className="faq">
      <button onClick={() => setOpen(!open)} aria-expanded={open}>{q}</button>
      <AnimatePresence initial={false}>
        {open && (
          <motion.p initial={{ height: 0, opacity: 0 }} animate={{ height: "auto", opacity: 1 }} exit={{ height: 0, opacity: 0 }}>
            {a}
          </motion.p>
        )}
      </AnimatePresence>
    </div>
  );
}

export default function App() {
  return (
    <main>
      <section className="hero">
        <h1>Coffee roasted this morning</h1>
        <p>From Bandung to your door.</p>
        <a className="btn" href="#shop">Shop beans</a>
      </section>
      <section className="features">
        {features.map((f) => (
          <article className="card" key={f.title}>
            <h3>{f.title}</h3>
            <p>{f.text}</p>
          </article>
        ))}
      </section>
      <section className="faqs">
        <h2>Questions</h2>
        {faqs.map((f) => <Faq key={f.q} {...f} />)}
      </section>
      <footer>© 2026 Sangrai</footer>
    </main>
  );
}
