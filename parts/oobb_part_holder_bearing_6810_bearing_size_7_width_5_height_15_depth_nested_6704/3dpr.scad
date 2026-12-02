$fn = 50;

difference() {
	union() {
		translate(v = [0, 0, 0]) {
			rotate(a = [0, 0, 0]) {
				difference() {
					union() {
						translate(v = [0, 0, 7.5]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -7.5]) {
											hull() {
												translate(v = [-45.5, 30.5, 0]) {
													cylinder(h = 15, r = 7);
												}
												translate(v = [45.5, 30.5, 0]) {
													cylinder(h = 15, r = 7);
												}
												translate(v = [-45.5, -30.5, 0]) {
													cylinder(h = 15, r = 7);
												}
												translate(v = [45.5, -30.5, 0]) {
													cylinder(h = 15, r = 7);
												}
											}
										}
									}
									union() {
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -3.58]) {
															cylinder(h = 7.16, r = 32.7);
														}
													}
													union() {
														translate(v = [0, 0, -3.59]) {
															cylinder(h = 7.18, r = 24.85);
														}
													}
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -22.5]) {
															cylinder(h = 45, r = 29.275000000000002);
														}
													}
													union() {
														translate(v = [0, 0, -22.51]) {
															cylinder(h = 45.02, r = 28.275000000000002);
														}
													}
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -2.08]) {
															cylinder(h = 4.16, r = 13.7);
														}
													}
													union() {
														translate(v = [0, 0, -2.09]) {
															cylinder(h = 4.18, r = 9.85);
														}
													}
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -22.5]) {
															cylinder(h = 45, r = 12.274999999999999);
														}
													}
													union() {
														translate(v = [0, 0, -22.51]) {
															cylinder(h = 45.02, r = 11.575);
														}
													}
												}
											}
										}
										translate(v = [32.16411, 17.17404, 6]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [-17.17404, 32.16411, -6]) {
											rotate(a = [0, 180, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [-32.16411, -17.17404, 6]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [17.17404, -32.16411, -6]) {
											rotate(a = [0, 180, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [20.35031, 5.3388, 6]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [-20.35031, -5.3388, -6]) {
											rotate(a = [0, 180, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [5.39325, 5.39325, 6]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [-5.39325, -5.39325, -6]) {
											rotate(a = [0, 180, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [0, 0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, -30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, -15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, 0.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, 15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, 30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-30.0, -30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-30.0, 30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-15.0, -15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-15.0, 15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [15.0, -15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [15.0, 15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [30.0, -30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [30.0, 30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [45.0, -30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [45.0, -15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [45.0, 0.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [45.0, 15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [45.0, 30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-45.0, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-45.0, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-45.0, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, -30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, -15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, 15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, 30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-30.0, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-30.0, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-22.5, -30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-22.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-22.5, 30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-15.0, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-15.0, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-7.5, -15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-7.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-7.5, 15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [0.0, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [0.0, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [0.0, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [0.0, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [7.5, -15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [7.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [7.5, 15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [15.0, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [15.0, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [22.5, -30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [22.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [22.5, 30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [30.0, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [30.0, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, -30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, -15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, 15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, 30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [45.0, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [45.0, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [45.0, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [45.0, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-250, -250, 0]) {
											cube(size = [500, 500, 500]);
										}
									}
								}
							}
						}
						translate(v = [115, 0, 7.5]) {
							rotate(a = [180, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -7.5]) {
											hull() {
												translate(v = [-45.5, 30.5, 0]) {
													cylinder(h = 15, r = 7);
												}
												translate(v = [45.5, 30.5, 0]) {
													cylinder(h = 15, r = 7);
												}
												translate(v = [-45.5, -30.5, 0]) {
													cylinder(h = 15, r = 7);
												}
												translate(v = [45.5, -30.5, 0]) {
													cylinder(h = 15, r = 7);
												}
											}
										}
									}
									union() {
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -3.58]) {
															cylinder(h = 7.16, r = 32.7);
														}
													}
													union() {
														translate(v = [0, 0, -3.59]) {
															cylinder(h = 7.18, r = 24.85);
														}
													}
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -22.5]) {
															cylinder(h = 45, r = 29.275000000000002);
														}
													}
													union() {
														translate(v = [0, 0, -22.51]) {
															cylinder(h = 45.02, r = 28.275000000000002);
														}
													}
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -2.08]) {
															cylinder(h = 4.16, r = 13.7);
														}
													}
													union() {
														translate(v = [0, 0, -2.09]) {
															cylinder(h = 4.18, r = 9.85);
														}
													}
												}
											}
										}
										translate(v = [0, 0, 0]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -22.5]) {
															cylinder(h = 45, r = 12.274999999999999);
														}
													}
													union() {
														translate(v = [0, 0, -22.51]) {
															cylinder(h = 45.02, r = 11.575);
														}
													}
												}
											}
										}
										translate(v = [32.16411, 17.17404, 6]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [-17.17404, 32.16411, -6]) {
											rotate(a = [0, 180, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [-32.16411, -17.17404, 6]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [17.17404, -32.16411, -6]) {
											rotate(a = [0, 180, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [20.35031, 5.3388, 6]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [-20.35031, -5.3388, -6]) {
											rotate(a = [0, 180, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [5.39325, 5.39325, 6]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [-5.39325, -5.39325, -6]) {
											rotate(a = [0, 180, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -9.0]) {
															rotate(a = [0, 0, 0]) {
																difference() {
																	union() {
																		translate(v = [0, 0, -250]) {
																			linear_extrude(height = 250) {
																				polygon(points = [[3.4619999999999997, 0.0], [1.7310000000000003, 2.9981799479017264], [-1.7309999999999992, 2.9981799479017264], [-3.4619999999999997, 4.2397272186481365e-16], [-1.7310000000000014, -2.998179947901726], [1.7309999999999977, -2.9981799479017277]]);
																			}
																		}
																		translate(v = [-1.75, -3.25, -250.3]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, -250.60000000000002]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [-1.75, -3.25, 0]) {
																			cube(size = [3.5, 6.5, 0.3]);
																		}
																		translate(v = [-1.75, -1.75, 0.3]) {
																			cube(size = [3.5, 3.5, 0.3]);
																		}
																		translate(v = [0, 0, -100.0]) {
																			cylinder(h = 200, r = 1.8);
																		}
																	}
																	union();
																}
															}
														}
														translate(v = [0, 0, -1.9]) {
															cylinder(h = 1.9, r1 = 1.8, r2 = 3.6);
														}
														cylinder(h = 250, r = 3.6);
														translate(v = [0, 0, -12.0]) {
															cylinder(h = 12, r = 1.8);
														}
													}
													union();
												}
											}
										}
										translate(v = [0, 0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, -30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, -15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, 0.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, 15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, 30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-30.0, -30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-30.0, 30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-15.0, -15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-15.0, 15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [15.0, -15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [15.0, 15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [30.0, -30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [30.0, 30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [45.0, -30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [45.0, -15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [45.0, 0.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [45.0, 15.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [45.0, 30.0, -8.5]) {
											cylinder(h = 17, r = 3.25);
										}
										translate(v = [-45.0, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-45.0, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-45.0, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-45.0, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, -30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, -15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, 15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-37.5, 30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-30.0, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-30.0, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-22.5, -30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-22.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-22.5, 30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-15.0, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-15.0, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-7.5, -15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-7.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-7.5, 15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [0.0, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [0.0, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [0.0, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [0.0, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [7.5, -15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [7.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [7.5, 15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [15.0, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [15.0, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [22.5, -30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [22.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [22.5, 30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [30.0, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [30.0, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, -30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, -15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, 0.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, 15.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [37.5, 30.0, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [45.0, -22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [45.0, -7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [45.0, 7.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [45.0, 22.5, -8.5]) {
											cylinder(h = 17, r = 1.8);
										}
										translate(v = [-250, -250, -500]) {
											cube(size = [500, 500, 500]);
										}
									}
								}
							}
						}
					}
					union();
				}
			}
		}
	}
	union();
}
