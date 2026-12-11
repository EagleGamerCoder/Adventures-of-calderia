"""This script manages the interactable elements of the menu.

Last updated: v0.0.7a

Classes:
    (Global)
    MenuButton(str, pygame.Rect, MenuButtonConfig) -> None
        render(pygame.Surface, float, tuple[int, int]) -> None  
        is_hovered(tuple[int, int]) -> bool
        get_font(int) -> pygame.font.Font
    MenuTitle(pygame.rect, MenuTitleConfig) -> None
        get_font(int) -> pygame.font.Font
        render(pygame.Surface, float, tuple[int, int]) -> None
        get_bottom() -> float
        get_height() -> float
    MenuUI(MenuButtonConfig, MenuTitleConfig, InputManager, pygame.Rect) -> None   
        create_buttons() -> None
        handle_events() -> None
        update(float) -> None
        render(pygame.Surface) -> None
        select_button(int) -> None
        get_selected_button() -> MenuButton | None

~~~~~~~~~~
Copyright 2026 EagleGamerCoder

Permission is hereby granted, free of charge, to any person obtaining a copy of this 
software and associated documentation files (the “Software”), to deal in the 
Software without restriction, including without limitation the rights to use, copy, 
modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, 
and to permit persons to whom the Software is furnished to do so, subject to the 
following conditions:

The above copyright notice and this permission notice shall be included in all copies 
or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, 
INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A 
PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT 
HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF 
CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE 
OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
~~~~~~~~~~

"""

from __future__ import annotations

import pygame

from core.config import MenuButtonConfig, MenuTitleConfig
from managers.input_manager import InputManager


class MenuButton:
    """Represents one individual interactive button."""

    def __init__(self, text: str, rect: pygame.Rect, config: MenuButtonConfig) -> None:
        self.text = text
        self.rect = rect
        self.config = config
        # Font attributes
        self.font_path = "assets/fonts/Merriweather.ttf"
        self.font_cache: dict[int, pygame.font.Font] = {}
        # Highlight button
        self.selected: bool = False
        # Interaction with button
        self.enabled: bool = True


    def render(self, surface: pygame.Surface, scale_factor: float, offset: tuple[int, int]) -> None:
        """Renders the button and its current visual state."""

        text_surface: pygame.Surface | None

        # Unpack the offset values
        offset_x, offset_y = offset

        # Calculate the display position
        display_x = round(self.rect.centerx * scale_factor + offset_x)
        display_y = round(self.rect.centery * scale_factor + offset_y)

        # Calculate the scaled font size
        display_font_size = round(self.config.font_size * scale_factor)

        #  Gets a chached or new font depending on the font size
        display_font =  self.get_font(display_font_size)

        # Check conditions to determine the state of the button
        if self.enabled:
            if self.selected:
                text_surface = display_font.render(self.text, True, self.config.selected_colour)
            else:
                text_surface = display_font.render(self.text, True, self.config.base_colour)
        else:
            text_surface = display_font.render(self.text, True, self.config.disabled_colour)

        if text_surface is not None:
            # Get the rect matching the text surface's dimensions
            text_rect = text_surface.get_rect()

            # Centre it with the display centred values
            text_rect.center = (display_x, display_y)

            # Display it
            surface.blit(text_surface, text_rect)


    def is_hovered(self, mouse_position: tuple[int, int]) -> bool:
        """Checks whether the mouse cursor is inside the button."""

        return self.rect.collidepoint(mouse_position)

    def get_font(self, font_size: int) -> pygame.font.Font:
        """Returns the font of the font size given via the cache."""

        # Check the cache for a cached font size
        if font_size in self.font_cache:
            return self.font_cache[font_size]

        # Create a new font and add it to the cache if not
        # (font path, font size)
        font = pygame.font.Font(self.font_path, font_size)
        self.font_cache[font_size] = font

        return font


class MenuTitle:
    """Represents one title element."""

    def __init__(self, menu_rect: pygame.Rect, config: MenuTitleConfig) -> None:
        self.menu_rect = menu_rect
        self.config = config

        self.vertical_offset: float = 0.0

        # Font attributes
        self.font_path = "assets/fonts/Merriweather.ttf"
        self.font_cache: dict[int, pygame.font.Font] = {}


    def render(self, surface: pygame.Surface, scale_factor: float, offset: tuple[int, int]) -> None:
        """Renders the title text surfaces."""

        title_text_surface: pygame.Surface | None
        subtitle_text_surface: pygame.Surface | None

        # Unpack the offset values
        offset_x, offset_y = offset

        # Calculate the scaled font sizes
        title_font_size = round(self.config.title_font_size * scale_factor)
        subtitle_font_size = round(self.config.subtitle_font_size * scale_factor)

        # Retrieve both fonts
        title_font = self.get_font(title_font_size)
        subtitle_font = self.get_font(subtitle_font_size)

        # Calculate the positions of the subtitle text surface
        x = round(self.menu_rect.centerx * scale_factor + offset_x)

        # Complex M A T H S that I honestly have no clue how to describe
        subttle_y = round((self.menu_rect.top + (self.menu_rect.height * self.config.vertical_position) + self.vertical_offset) * scale_factor + offset_y)

        # Render the both the text surfaces
        subtitle_text_surface = subtitle_font.render(self.config.subtitle, True, self.config.subtitle_colour)
        title_text_surface = title_font.render(self.config.title, True, self.config.title_colour)

        # Center the subtitle it if it exists and extract both surfaces' rect's
        if subtitle_text_surface is not None and title_text_surface is not None:
            subtitle_text_rect = subtitle_text_surface.get_rect()
            title_text_rect = title_text_surface.get_rect()
            subtitle_text_rect.center = (x, subttle_y)

            # Calculate the title's y coord based upon the subtitle's position
            title_y = round(subtitle_text_rect.bottom + self.config.line_spacing * scale_factor)

            # Centre the title 
            title_text_rect.centerx = x
            title_text_rect.top = title_y

            # Display both text surfaces
            surface.blit(subtitle_text_surface, subtitle_text_rect)
            surface.blit(title_text_surface, title_text_rect)


    def get_font(self, font_size: int) -> pygame.font.Font:
        """Returns the font of the font size given via the cache."""

        # Check the cache for a cached font size
        if font_size in self.font_cache:
            return self.font_cache[font_size]

        # Create a new font and add it to the cache if not
        # (font path, font size)
        font = pygame.font.Font(self.font_path, font_size)
        self.font_cache[font_size] = font

        return font


    def get_bottom(self) -> float:
        """Calculates the bottom edge of the title."""

        # Gets both fonts
        subtitle_font = self.get_font(self.config.subtitle_font_size)
        title_font = self.get_font(self.config.title_font_size)

        # Gets the subtitles center y coord
        subtitle_y = (self.menu_rect.top + self.menu_rect.height * self.config.vertical_position + self.vertical_offset)

        # Gets both font's heights and gets their y space occupied
        subtitle_height = subtitle_font.get_height()
        title_height = title_font.get_height()

        # Finds the top of the title
        # '(subtitle_height / 2)' finds the bottom edge relative to the centre
        # 'line_spacing' adds the gap before the title
        title_top = (subtitle_y + (subtitle_height / 2) + self.config.line_spacing)

        # Adds the top of the title to the whole title height to find the bottom edge coord
        return title_top + title_height

    def get_height(self) -> float:
        """Calculates the total height occupied by the title."""

        # Gets both font surfaces
        subtitle_font = self.get_font(self.config.subtitle_font_size)
        title_font = self.get_font(self.config.title_font_size)

        # Gets the height of both surfaces
        subtitle_height = subtitle_font.get_height()
        title_height = title_font.get_height()

        # Calculates the overall height
        return subtitle_height + self.config.line_spacing + title_height


class MenuUI:
    """Manages all the buttons and coordinates their interaction and rendering."""

    def __init__(self, config_button: MenuButtonConfig, config_title: MenuTitleConfig, input_manager: InputManager, menu_rect: pygame.Rect) -> None:
        self.config_button = config_button
        self.config_title = config_title
        self.input_manager = input_manager
        self.menu_rect = menu_rect
        self.buttons: list[MenuButton] = []
        # -1 means that no button is selected
        self.selected_index: int = -1

        # Create the needed elements
        self.title = MenuTitle(self.menu_rect, self.config_title)
        self.create_buttons()


    def create_buttons(self) -> None:

        if not self.config_button.items:
            return

        # Calculate the vertical occupied space
        button_height = (len(self.config_button.items) * self.config_button.height + (len(self.config_button.items) - 1) * self.config_button.spacing)

        # Calculate the height of the title
        title_height = self.title.get_height()

        # Calculate the complete menu height
        total_height = title_height + self.config_title.button_gap + button_height
        
        # Centre the elements vertically
        composition_top = self.menu_rect.top + (self.menu_rect.height - total_height) / 2

        # Move the title down to the composition's starting position (Through the menu title class)
        self.title.vertical_offset = composition_top - self.menu_rect.top

        # Find the subtitle's original centre position by getting the font obj
        subtitle_font = self.title.get_font(self.config_title.subtitle_font_size)
        original_subtitle_y = self.menu_rect.top + (self.menu_rect.height * self.config_title.vertical_position)

        # Calculate where the subtitle needs to be
        desired_subtitle_y = composition_top + subtitle_font.get_height() / 2

        # Move the title to its new position
        self.title.vertical_offset = desired_subtitle_y - original_subtitle_y

        # Calculate the starting position of the buttons
        button_top = composition_top + title_height + self.config_title.button_gap

        # Iterate over every button to be created
        for button in self.config_button.items:

            # Left, Top, Width, Height
            rect = pygame.Rect(0, button_top, self.config_button.width, self.config_button.height)

            # Centre button horizontally
            rect.centerx = self.menu_rect.centerx

            # Create the button obj
            menu_button = MenuButton(button, rect, self.config_button)
            self.buttons.append(menu_button)

            # Increment the y value
            button_top += (self.config_button.height + self.config_button.spacing)


    def handle_events(self) -> None:
        """Processes keyboard and mouse input for menu interaction."""

        # Check if MB1 was pressed
        if self.input_manager.mouse_pressed:
            
            # Iterate through every button
            for index, button in enumerate(self.buttons):

                # Check the position of the button against the position of the mouse
                if button.is_hovered(self.input_manager.mouse_position) and button.enabled:

                    # Update the index
                    self.select_button(index)
        

    def update(self, delta_time: float) -> None:
        """Updates the state of menu elements."""

        # Get the mouse's virtual position from the input manager
        mouse_position = self.input_manager.mouse_position

        # Reset the selected index
        self.selected_index = -1

        # Iterates through each button
        for index, button in enumerate(self.buttons):

            # Checks if the button is being hovered over by the mouse
            if button.enabled and button.is_hovered(mouse_position):
                self.select_button(index)
                break

        else:
            self.select_button(-1)
        

    def render(self, surface: pygame.Surface, scale_factor: float, offset: tuple[int, int]) -> None:
        """Renders all menu elements onto the given surface."""

        # Render the title and subtitle
        self.title.render(surface, scale_factor, offset)

        # Iterates through each button
        for button in self.buttons:

            # Forwards the rendering call
            button.render(surface, scale_factor, offset)


    def select_button(self, index: int) -> None:
        """Changes the currently selected menu button."""

        self.selected_index = index

        # Loop through the buttons
        for b_index, button in enumerate(self.buttons):

            # Select the button if it's index matches the selected index
            if index == b_index and button.enabled:
                button.selected = True

            else:
                button.selected = False


    def get_selected_button(self) -> MenuButton | None:
        """Returns the currently selected button, if one exists."""

        if 0 <= self.selected_index < len(self.buttons):
            return self.buttons[self.selected_index]
        return None