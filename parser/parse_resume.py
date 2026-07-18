import json
from pathlib import Path
from parser.fuzzy_matcher import fuzzy_match

class ResumeParser:

    def __init__(
        self,
        config_path="parser/resume_config.json",
        resume_path= "storage/resume.txt"
    ):
        with open(config_path, encoding="utf-8") as f:
            self.config=json.load(f)

        self.resume_text=Path(resume_path).read_text(encoding="utf-8", errors="ignore")

        self.lines=[
            line.strip()
            for line in self.resume_text.splitlines()
            if line.strip()
        ] 

    def parse(self):
            return {

            "education": self.parse_education(),

            "experience": self.parse_experience(),

            "projects": self.parse_projects(),

            "skills": self.parse_skills(),

            "courses": self.parse_courses(),

            "achievements": self.parse_achievements()
        }

    def parse_education(self):
            return {
            "tenth_score":None,
            "twelth_score":None,
            "graduation_score":None
            }

    def parse_experience(self):
        section_text=self.extract_section(self.config["experience"]["section"])
        return self._parse_format("experience", section_text, self.config["experience"]["entry_separator"] )
            
    def parse_projects(self):
        section_text=self.extract_section(self.config["projects"]["section"]) 
        return self._parse_format("projects", section_text, self.config["projects"]["entry_separator"] )      

    def parse_skills(self):
        section_text=self.extract_section(self.config["skills"]["section"])
        return self._parse_format("skills", section_text, self.config["skills"]["key_value_separator"] )

    def parse_courses(self):
        section_text= self.extract_section(self.config["courses"]["section"])
        return self._parse_format("skills", section_text, self.config["courses"]["key_value_separator"] )


    def parse_achievements(self):
        section_text= self.extract_section(self.config["achievements"]["section"]) 
        return self._parse_format("achievements", section_text, self.config["achievements"]["entry_separator"] )

    def extract_section(self,section_name):
        possible_headers = []

        for line in self.lines:
            if len(line) <60:
                possible_headers.append(line)

        header = fuzzy_match(
            section_name,
            possible_headers
        )

        if header is None:
            return ""

        start = self.lines.index(header)

        end = len(self.lines)

        for i in range(start + 1, len(self.lines)):

            candidate = self.lines[i]

            if len(candidate) < 60:

                if fuzzy_match(
                    candidate,
                    [
                        self.config["experience"]["section"],
                        self.config["projects"]["section"],
                        self.config["skills"]["section"],
                        self.config["courses"]["section"],
                        self.config["achievements"]["section"]
                    ],
                    threshold=90
                ):
                    end = i
                    break

        return "\n".join(
            self.lines[start + 1:end]
        )


    def _parse_key_value_section(self, section_text, separator):
        result={}

        if not section_text:
            return result

        for line in section_text.splitlines():
            line=line.strip()

            if not line:
                continue

            if separator not in line:       
                continue

            key, value=line.split(separator,1)
            key=key.strip()
            value=value.strip()

            if key:
                result[key]=value

        return result  

    def _parse_list(self, section_text, separator):
        result=[]

        if not section_text:
            return result

        for line in section_text.splitlines():
            line=line.strip()

            if not line:
                continue

            if separator not in line:
                continue

            entry = line.split(separator)[1]

            if entry:
                result.append(entry.strip())

        return result 


    def _parse_headings(self, section_text, separator):
        result=[]

        if not section_text:
            return result

        entries = section_text.split(separator) 

        for entry in entries:
            lines=entry.strip().splitlines()
            if not lines:
                continue
            heading = lines[0].strip()

            if heading:
                result.append(heading)

        return result   


    def _parse_format(self, section, section_text, separator):
        format=self.config[section]["format"]

        match format:
            case "list":
                return self._parse_list(section_text, separator)
            case "key_value_pair":
                return self._parse_key_value_section(section_text, separator)
            case "heading_list":
                return self._parse_headings(section_text,separator)








