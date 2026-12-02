$fn = 50;

difference() {
	union() {
		translate(v = [0, 0, 0]) {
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
										translate(v = [0, 0, -3.5]) {
											cylinder(h = 7.0, r = 32.5);
										}
									}
									union() {
										translate(v = [0, 0, -3.51]) {
											cylinder(h = 7.02, r = 25.0);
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
											cylinder(h = 45, r = 29.25);
										}
									}
									union() {
										translate(v = [0, 0, -22.51]) {
											cylinder(h = 45.02, r = 28.25);
										}
									}
								}
							}
						}
						translate(v = [0, 0, 0]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -2.0]) {
											cylinder(h = 4.0, r = 13.5);
										}
									}
									union() {
										translate(v = [0, 0, -2.01]) {
											cylinder(h = 4.02, r = 10.0);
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
											cylinder(h = 45, r = 12.25);
										}
									}
									union() {
										translate(v = [0, 0, -22.51]) {
											cylinder(h = 45.02, r = 11.55);
										}
									}
								}
							}
						}
						translate(v = [32.16411, 17.17404, 6]) {
							rotate(a = [0, 0, 0]) {
								difference() {
									union() {
										translate(v = [0, 0, -9.5]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -250]) {
															linear_extrude(height = 250) {
																polygon(points = [[3.1734999999999998, 0.0], [1.5867500000000003, 2.7483316189099156], [-1.5867499999999992, 2.748331618909916], [-3.1734999999999998, 3.886416617094125e-16], [-1.5867500000000012, -2.748331618909915], [1.5867499999999977, -2.748331618909917]]);
															}
														}
														translate(v = [0, 0, -100.0]) {
															cylinder(h = 200, r = 1.5);
														}
													}
													union();
												}
											}
										}
										translate(v = [0, 0, -1.7]) {
											cylinder(h = 1.7, r1 = 1.5, r2 = 2.9);
										}
										cylinder(h = 250, r = 2.9);
										translate(v = [0, 0, -12.0]) {
											cylinder(h = 12, r = 1.5);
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
										translate(v = [0, 0, -9.5]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -250]) {
															linear_extrude(height = 250) {
																polygon(points = [[3.1734999999999998, 0.0], [1.5867500000000003, 2.7483316189099156], [-1.5867499999999992, 2.748331618909916], [-3.1734999999999998, 3.886416617094125e-16], [-1.5867500000000012, -2.748331618909915], [1.5867499999999977, -2.748331618909917]]);
															}
														}
														translate(v = [0, 0, -100.0]) {
															cylinder(h = 200, r = 1.5);
														}
													}
													union();
												}
											}
										}
										translate(v = [0, 0, -1.7]) {
											cylinder(h = 1.7, r1 = 1.5, r2 = 2.9);
										}
										cylinder(h = 250, r = 2.9);
										translate(v = [0, 0, -12.0]) {
											cylinder(h = 12, r = 1.5);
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
										translate(v = [0, 0, -9.5]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -250]) {
															linear_extrude(height = 250) {
																polygon(points = [[3.1734999999999998, 0.0], [1.5867500000000003, 2.7483316189099156], [-1.5867499999999992, 2.748331618909916], [-3.1734999999999998, 3.886416617094125e-16], [-1.5867500000000012, -2.748331618909915], [1.5867499999999977, -2.748331618909917]]);
															}
														}
														translate(v = [0, 0, -100.0]) {
															cylinder(h = 200, r = 1.5);
														}
													}
													union();
												}
											}
										}
										translate(v = [0, 0, -1.7]) {
											cylinder(h = 1.7, r1 = 1.5, r2 = 2.9);
										}
										cylinder(h = 250, r = 2.9);
										translate(v = [0, 0, -12.0]) {
											cylinder(h = 12, r = 1.5);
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
										translate(v = [0, 0, -9.5]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -250]) {
															linear_extrude(height = 250) {
																polygon(points = [[3.1734999999999998, 0.0], [1.5867500000000003, 2.7483316189099156], [-1.5867499999999992, 2.748331618909916], [-3.1734999999999998, 3.886416617094125e-16], [-1.5867500000000012, -2.748331618909915], [1.5867499999999977, -2.748331618909917]]);
															}
														}
														translate(v = [0, 0, -100.0]) {
															cylinder(h = 200, r = 1.5);
														}
													}
													union();
												}
											}
										}
										translate(v = [0, 0, -1.7]) {
											cylinder(h = 1.7, r1 = 1.5, r2 = 2.9);
										}
										cylinder(h = 250, r = 2.9);
										translate(v = [0, 0, -12.0]) {
											cylinder(h = 12, r = 1.5);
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
										translate(v = [0, 0, -9.5]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -250]) {
															linear_extrude(height = 250) {
																polygon(points = [[3.1734999999999998, 0.0], [1.5867500000000003, 2.7483316189099156], [-1.5867499999999992, 2.748331618909916], [-3.1734999999999998, 3.886416617094125e-16], [-1.5867500000000012, -2.748331618909915], [1.5867499999999977, -2.748331618909917]]);
															}
														}
														translate(v = [0, 0, -100.0]) {
															cylinder(h = 200, r = 1.5);
														}
													}
													union();
												}
											}
										}
										translate(v = [0, 0, -1.7]) {
											cylinder(h = 1.7, r1 = 1.5, r2 = 2.9);
										}
										cylinder(h = 250, r = 2.9);
										translate(v = [0, 0, -12.0]) {
											cylinder(h = 12, r = 1.5);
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
										translate(v = [0, 0, -9.5]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -250]) {
															linear_extrude(height = 250) {
																polygon(points = [[3.1734999999999998, 0.0], [1.5867500000000003, 2.7483316189099156], [-1.5867499999999992, 2.748331618909916], [-3.1734999999999998, 3.886416617094125e-16], [-1.5867500000000012, -2.748331618909915], [1.5867499999999977, -2.748331618909917]]);
															}
														}
														translate(v = [0, 0, -100.0]) {
															cylinder(h = 200, r = 1.5);
														}
													}
													union();
												}
											}
										}
										translate(v = [0, 0, -1.7]) {
											cylinder(h = 1.7, r1 = 1.5, r2 = 2.9);
										}
										cylinder(h = 250, r = 2.9);
										translate(v = [0, 0, -12.0]) {
											cylinder(h = 12, r = 1.5);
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
										translate(v = [0, 0, -9.5]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -250]) {
															linear_extrude(height = 250) {
																polygon(points = [[3.1734999999999998, 0.0], [1.5867500000000003, 2.7483316189099156], [-1.5867499999999992, 2.748331618909916], [-3.1734999999999998, 3.886416617094125e-16], [-1.5867500000000012, -2.748331618909915], [1.5867499999999977, -2.748331618909917]]);
															}
														}
														translate(v = [0, 0, -100.0]) {
															cylinder(h = 200, r = 1.5);
														}
													}
													union();
												}
											}
										}
										translate(v = [0, 0, -1.7]) {
											cylinder(h = 1.7, r1 = 1.5, r2 = 2.9);
										}
										cylinder(h = 250, r = 2.9);
										translate(v = [0, 0, -12.0]) {
											cylinder(h = 12, r = 1.5);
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
										translate(v = [0, 0, -9.5]) {
											rotate(a = [0, 0, 0]) {
												difference() {
													union() {
														translate(v = [0, 0, -250]) {
															linear_extrude(height = 250) {
																polygon(points = [[3.1734999999999998, 0.0], [1.5867500000000003, 2.7483316189099156], [-1.5867499999999992, 2.748331618909916], [-3.1734999999999998, 3.886416617094125e-16], [-1.5867500000000012, -2.748331618909915], [1.5867499999999977, -2.748331618909917]]);
															}
														}
														translate(v = [0, 0, -100.0]) {
															cylinder(h = 200, r = 1.5);
														}
													}
													union();
												}
											}
										}
										translate(v = [0, 0, -1.7]) {
											cylinder(h = 1.7, r1 = 1.5, r2 = 2.9);
										}
										cylinder(h = 250, r = 2.9);
										translate(v = [0, 0, -12.0]) {
											cylinder(h = 12, r = 1.5);
										}
									}
									union();
								}
							}
						}
						translate(v = [0, 0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [-45.0, -30.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [-45.0, -15.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [-45.0, 0.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [-45.0, 15.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [-45.0, 30.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [-30.0, -30.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [-30.0, 30.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [-15.0, -15.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [-15.0, 15.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [15.0, -15.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [15.0, 15.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [30.0, -30.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [30.0, 30.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [45.0, -30.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [45.0, -15.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [45.0, 0.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [45.0, 15.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [45.0, 30.0, -8.5]) {
							cylinder(h = 17, r = 3.0);
						}
						translate(v = [-45.0, -22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-45.0, -7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-45.0, 7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-45.0, 22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-37.5, -30.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-37.5, -22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-37.5, -15.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-37.5, -7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-37.5, 0.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-37.5, 7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-37.5, 15.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-37.5, 22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-37.5, 30.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-30.0, -22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-30.0, 22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-22.5, -30.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-22.5, 0.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-22.5, 30.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-15.0, -7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-15.0, 7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-7.5, -15.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-7.5, 0.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [-7.5, 15.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [0.0, -22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [0.0, -7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [0.0, 7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [0.0, 22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [7.5, -15.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [7.5, 0.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [7.5, 15.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [15.0, -7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [15.0, 7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [22.5, -30.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [22.5, 0.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [22.5, 30.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [30.0, -22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [30.0, 22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [37.5, -30.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [37.5, -22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [37.5, -15.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [37.5, -7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [37.5, 0.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [37.5, 7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [37.5, 15.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [37.5, 22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [37.5, 30.0, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [45.0, -22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [45.0, -7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [45.0, 7.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
						translate(v = [45.0, 22.5, -8.5]) {
							cylinder(h = 17, r = 1.5);
						}
					}
				}
			}
		}
	}
	union();
}
