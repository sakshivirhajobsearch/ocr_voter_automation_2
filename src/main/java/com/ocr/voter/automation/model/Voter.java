package com.ocr.voter.automation.model;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonProperty;

@JsonIgnoreProperties(ignoreUnknown = true)
public class Voter {

	private int grid;
	private String file;
	private int page;
	private int column;

	@JsonProperty("name")
	private String name;

	@JsonProperty("epic")
	private String epicNumber;

	@JsonProperty("father")
	private String fatherOrHusbandName;

	@JsonProperty("age")
	private String age;

	@JsonProperty("gender")
	private String gender;

	// ✅ Constructors
	public Voter() {
	}

	public Voter(int grid, String file, int page, int column, String name, String epicNumber,
			String fatherOrHusbandName, String age, String gender) {

		this.grid = grid;
		this.file = file;
		this.page = page;
		this.column = column;
		this.name = name;
		this.epicNumber = epicNumber;
		this.fatherOrHusbandName = fatherOrHusbandName;
		this.age = age;
		this.gender = gender;
	}

	// ✅ Getters & Setters

	public int getGrid() {
		return grid;
	}

	public void setGrid(int grid) {
		this.grid = grid;
	}

	public String getFile() {
		return file;
	}

	public void setFile(String file) {
		this.file = file;
	}

	public int getPage() {
		return page;
	}

	public void setPage(int page) {
		this.page = page;
	}

	public int getColumn() {
		return column;
	}

	public void setColumn(int column) {
		this.column = column;
	}

	public String getName() {
		return name;
	}

	public void setName(String name) {
		this.name = name;
	}

	public String getEpicNumber() {
		return epicNumber;
	}

	public void setEpicNumber(String epicNumber) {
		this.epicNumber = epicNumber;
	}

	public String getFatherOrHusbandName() {
		return fatherOrHusbandName;
	}

	public void setFatherOrHusbandName(String fatherOrHusbandName) {
		this.fatherOrHusbandName = fatherOrHusbandName;
	}

	public String getAge() {
		return age;
	}

	public void setAge(String age) {
		this.age = age;
	}

	public String getGender() {
		return gender;
	}

	public void setGender(String gender) {
		this.gender = gender;
	}

	// ✅ STRICT FORMAT OUTPUT (IMPORTANT 🔥)
	@Override
	public String toString() {
		return "\n---------------------------------\n" + "ग्रिड नंबर : " + grid + "\n" + "फ़ाइल का नाम : " + file + "\n"
				+ "पेज नंबर : " + page + "\n" + "कॉलम : " + column + "\n" + "निर्वाचक का नाम : " + name + "\n"
				+ "विवरण :\n" + "   EPIC number : " + epicNumber + "\n" + "   पिता or पति का नाम : "
				+ fatherOrHusbandName + "\n" + "   उम्र : " + age + "\n" + "   लिंग : " + gender + "\n"
				+ "---------------------------------\n";
	}
}