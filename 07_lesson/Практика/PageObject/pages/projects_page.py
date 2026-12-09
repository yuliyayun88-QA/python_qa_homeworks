from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException


# Локаторы элементов
#PROJECT_MENU = (By.CSS_SELECTOR, "[href='/project']")
#PROJECT_PAGE_TITLE = (By.TAG_NAME, "h1")

#NEW_PROJECT_BUTTON = (By.CSS_SELECTOR, "a.btn.btn-sm.btn-success") # a.gf-link-button  .gf-page-bar__actions
#PROJECT_TITLE_INPUT = (By.ID, "projectTitle")
#CREATE_BUTTON = (By.CSS_SELECTOR, "button.btn-success[type='submit']") # .float-right
#PROJECTS_LIST = (By.CLASS_NAME, "gf-project-card") # .h3.mb-3
 #PROJECT_CARD_TITLE = (By.CSS_SELECTOR, "h6.mb-0 a") # .gf-entity-card

 #NEW_PROJECT_BUTTON = (By.CSS_SELECTOR, "a.btn.btn-sm.btn-success.height-fit-content[href='/project/create']")
 #PROJECT_TITLE_INPUT = (By.ID, "projectTitle")
#CREATE_BUTTON = (By.CSS_SELECTOR, "button.btn.btn-sm.btn-success.float-right[type='submit']")
#PROJECTS_LIST = (By.CSS_SELECTOR, "div.projects-list__list.--columns")
#PROJECT_CARD_TITLE = (By.CSS_SELECTOR, "h6.mb-0 a")


class ProjectsPage:
    # Локаторы элементов
    PROJECT_PAGE_TITLE = (By.TAG_NAME, "h1")
    NEW_PROJECT_BUTTON = (By.CSS_SELECTOR, "a[aria-label='Новый проект']")
    PROJECT_TITLE_INPUT = (By.ID, "projectTitle")
    CREATE_BUTTON = (By.CSS_SELECTOR, ".float-right")
    PROJECT_CARDS = (By.CLASS_NAME, "gf-project-card")
    PROJECT_TITLE_IN_CARD = (By.CSS_SELECTOR, "h6.mb-0 a")

    def __init__(self, driver):
        self.driver = driver
        self.url = "https://gitflic.ru/project/"
        self.wait = WebDriverWait(self.driver, 10)

    def open(self):
        self.driver.get(self.url)
        self.wait.until(EC.presence_of_element_located(self.PROJECT_PAGE_TITLE))

    def click_new_project(self):
        self.driver.find_element(*self.NEW_PROJECT_BUTTON).click()

    def create_project(self, project_name):
        # Заполняем название
        title_field = self.wait.until(EC.presence_of_element_located(self.PROJECT_TITLE_INPUT))
        title_field.clear()
        title_field.send_keys(project_name)

        # Скроллим и нажимаем создать
        create_btn = self.driver.find_element(*self.CREATE_BUTTON)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", create_btn)
        create_btn.click()

    def get_project_names(self):
        # Получаем все карточки проектов
        cards = self.wait.until(EC.presence_of_all_elements_located(self.PROJECT_CARDS))
        names = []

        for card in cards:
            try:
                # Ищем название внутри карточки
                title_element = card.find_element(*self.PROJECT_TITLE_IN_CARD)
                names.append(title_element.text)
            except NoSuchElementException:
                continue

        print(f"Найдено проектов: {len(names)}")
        return names
