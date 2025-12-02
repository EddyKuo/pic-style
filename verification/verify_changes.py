
from playwright.sync_api import sync_playwright
import os
import time

def run():
    cwd = os.getcwd()
    html_path = 'file://' + os.path.join(cwd, 'index.html')

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        print(f'Loading {html_path}...')
        page.goto(html_path)

        page.wait_for_selector('#gl-canvas')
        page.wait_for_selector('#split-view-btn')

        # 1. Verify Split View Button
        split_btn = page.locator('#split-view-btn')
        print('Clicking Split View button...')
        split_btn.click()

        time.sleep(1)

        classes = split_btn.get_attribute('class')
        if 'active' not in classes:
            print(f'Error: Split view button missing active class. Got: {classes}')
        else:
            print('Split view button activated.')

        # 2. Verify Number Inputs
        print('Checking number inputs...')
        page.wait_for_selector('#temperature-slider-num')

        # Trigger slider input event manually
        page.evaluate("""
            const el = document.getElementById('temperature-slider');
            el.value = 50;
            el.dispatchEvent(new Event('input'));
        """)

        temp_num = page.locator('#temperature-slider-num')
        val = temp_num.input_value()
        if val != '50':
            print(f'Error: Expected 50, got {val}')
        else:
            print('Slider -> Number sync ok')

        # Trigger number input event manually
        page.evaluate("""
            const el = document.getElementById('grain-intensity-slider-num');
            el.value = 80;
            el.dispatchEvent(new Event('input'));
        """)

        grain_slider = page.locator('#grain-intensity-slider')
        val_slider = grain_slider.input_value()
        if val_slider != '80':
            print(f'Error: Expected 80, got {val_slider}')
        else:
            print('Number -> Slider sync ok')

        page.screenshot(path='verification/verification.png')
        browser.close()

if __name__ == '__main__':
    run()
