// Rascunho NÃO COMPILADO. Somente dados sintéticos; não é ingresso secreto.
use iced::{Element, Theme};
use iced::widget::{button, column, text, text_input};
#[derive(Default)]
struct Lab { dark: bool, fake: String, locked: bool }
#[derive(Debug, Clone)]
enum Message { Toggle, Input(String), Lock, Open }
fn update(s: &mut Lab, m: Message) {
    match m {
        Message::Toggle => s.dark = !s.dark,
        Message::Input(v) if !s.locked => s.fake = v,
        Message::Input(_) => {},
        Message::Lock => { s.locked = true; s.fake.clear(); },
        Message::Open => s.locked = false,
    }
}
fn view(s: &Lab) -> Element<'_, Message> {
    let c = column![text("LABORATÓRIO — NÃO DIGITE CREDENCIAIS REAIS"),
        button("Alternar tema").on_press(Message::Toggle),
        button("Bloquear").on_press(Message::Lock),
        button("Abrir simulação").on_press(Message::Open)].spacing(12).padding(24);
    if s.locked { c.push(text("Bloqueado (simulado)")).into() }
    else { c.push(text_input("Somente texto fictício", &s.fake).secure(true).on_input(Message::Input)).into() }
}
fn main() -> iced::Result {
    iced::application(Lab::default, update, view)
        .theme(|s: &Lab| if s.dark { Theme::Dark } else { Theme::Light })
        .run()
}
