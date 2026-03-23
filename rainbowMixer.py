import flet as ft

def main(page: ft.Page):

    def change(e):
        b = int(sliderBlue.value)
        r = int(sliderRed.value)
        g = int(sliderGreen.value)
        page.bgcolor =f"#{r:02x}{g:02x}{b:02x}"
        sliderBlue.label = str(b)
        sliderRed.label = str(r)
        sliderGreen.label = str(g)

        page.update()

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    sliderBlue = ft.Slider(label="0", value=0, min=0, max=255, divisions=255, on_change=change)
    sliderRed = ft.Slider(label="0", value=0, min=0, max=255, divisions=255, on_change=change)
    sliderGreen = ft.Slider(label="0", value=0, min=0, max=255, divisions=255, on_change=change)
    page.add(sliderGreen, sliderBlue, sliderRed)
ft.app(target=main)