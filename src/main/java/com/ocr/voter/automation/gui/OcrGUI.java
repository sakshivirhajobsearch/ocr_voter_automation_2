package com.ocr.voter.automation.gui;

import java.awt.BorderLayout;
import java.net.URL;
import java.util.Scanner;

import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JScrollPane;
import javax.swing.JTextArea;

public class OcrGUI {

	public static void main(String[] args) {

		JFrame frame = new JFrame("OCR Automation");
		JTextArea area = new JTextArea();
		JButton btn = new JButton("Run OCR");

		btn.addActionListener(e -> {
			try {
				URL url = new URL("http://localhost:8080/run");
				Scanner sc = new Scanner(url.openStream(), "UTF-8");

				StringBuilder sb = new StringBuilder();

				while (sc.hasNextLine()) {
					sb.append(sc.nextLine()).append("\n");
				}

				String output = sb.toString();

				// ✅ GUI OUTPUT
				area.setText(output);

				// ✅ SAME CONSOLE OUTPUT
				System.out.println("\n🔥 GUI OUTPUT:\n" + output);

			} catch (Exception ex) {
				ex.printStackTrace();
			}
		});

		frame.add(btn, BorderLayout.NORTH);
		frame.add(new JScrollPane(area), BorderLayout.CENTER);

		frame.setSize(900, 600);
		frame.setVisible(true);
	}
}