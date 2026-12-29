// Hồ Chứa Của Thận
export const CHAPTER_SCRIPT = {
 "n": 16,
 "id": "cothe-ch16",
 "v": 3,
 "icon": "💧",
 "cast": [
  "lichnho",
  "minh",
  "tanaka"
 ],
 "props": {
  "event1": {
   "model": "mi",
   "zone": "a",
   "at": [
    -11.96,
    0.4,
    -0.66
   ],
   "scale": 0.69,
   "rot": [
    0,
    -12,
    0
   ],
   "hidden": true
  },
  "ship1": {
   "model": "tau",
   "zone": "a",
   "at": [
    -13.56,
    1.39,
    -1.15
   ],
   "scale": 1.08,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "ship2": {
   "model": "tau",
   "zone": "b",
   "at": [
    -4.35,
    1.56,
    -1.28
   ],
   "scale": 0.91,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "rideCom2": {
   "model": "raft",
   "zone": "b",
   "at": [
    -2.45,
    0.12,
    -0.2
   ],
   "scale": 1.38,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true,
   "passenger": "com"
  },
  "event2": {
   "model": "nuoc",
   "zone": "b",
   "at": [
    -1.2400000000000002,
    0.91,
    -0.82
   ],
   "scale": 0.84,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "sluice0": {
   "model": "archway",
   "zone": "b",
   "at": [
    -2.1100000000000003,
    0.45,
    -1.21
   ],
   "scale": 1.82,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "sluice1": {
   "model": "archway",
   "zone": "b",
   "at": [
    -0.5700000000000001,
    0.45,
    -1.21
   ],
   "scale": 1.82,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "rideCom3": {
   "model": "raft",
   "zone": "b",
   "at": [
    1.25,
    0.12,
    -0.2
   ],
   "scale": 1.38,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true,
   "passenger": "com"
  },
  "event3": {
   "model": "giot",
   "zone": "b",
   "at": [
    2.41,
    0.38,
    -0.72
   ],
   "scale": 1.03,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "rideCom4": {
   "model": "raft",
   "zone": "c",
   "at": [
    11.4,
    0.12,
    -0.2
   ],
   "scale": 1.38,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true,
   "passenger": "com"
  },
  "event4": {
   "model": "nuoc",
   "zone": "c",
   "at": [
    12.56,
    0.38,
    -0.72
   ],
   "scale": 1.03,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "event5": {
   "model": "sohon",
   "zone": "a",
   "at": [
    -11.96,
    0.4,
    -0.66
   ],
   "scale": 0.59,
   "rot": [
    0,
    -12,
    0
   ],
   "hidden": true
  },
  "ship5": {
   "model": "tau",
   "zone": "a",
   "at": [
    -9.73,
    1.8,
    -1.08
   ],
   "scale": 0.77,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  }
 },
 "dress": [],
 "scenes": [
  {
   "zone": "a",
   "title": "Húp sạch nước dùng",
   "light": "morning",
   "travelMs": 5300,
   "camera": {
    "target": [
     -11.99,
     1.07,
     -0.53
    ],
    "dist": 6.07,
    "yaw": -5,
    "pitch": 6,
    "fov": 41
   },
   "close": {
    "target": [
     -11.99,
     1.07,
     -0.53
    ],
    "dist": 5.12,
    "yaw": -5,
    "pitch": 6,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -12.94,
     "z": 0.09,
     "yaw": 44,
     "y": 0
    },
    "lichnho": {
     "x": -13.82,
     "z": -0.52,
     "yaw": 49,
     "y": 0
    },
    "sao": {
     "x": -12.46,
     "z": -0.58,
     "yaw": 19,
     "y": 1.35
    },
    "minh": {
     "x": -10.96,
     "z": -0.08,
     "yaw": -45,
     "y": 0
    },
    "tanaka": {
     "x": -10.09,
     "z": -0.78,
     "yaw": -45,
     "y": 0
    }
   },
   "setup": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "rideCom2"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "sluice0"
    ],
    [
     "hide",
     "sluice1"
    ],
    [
     "hide",
     "rideCom3"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "rideCom4"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ],
    [
     "show",
     "event1"
    ],
    [
     "hold",
     "minh",
     "event1",
     {
      "offset": [
       0,
       0.025,
       0.263
      ]
     }
    ]
   ],
   "cham": [
    {
     "goc": "t1.c1",
     "at": "tanaka",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t1.c2",
     "at": "minh",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t1.c3",
     "at": "com",
     "d": [
      0,
      0.55,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t1.l1",
     "do": [
      [
       "face",
       "com",
       [
        -11,
        -0.04
       ]
      ]
     ]
    },
    {
     "goc": "t1.l2",
     "do": [
      [
       "glow",
       "event1",
       0.37,
       550,
       0
      ]
     ],
     "focus": {
      "target": [
       -11.92,
       0.71,
       -0.53
      ],
      "dist": 3.45,
      "yaw": 10,
      "pitch": 10,
      "fov": 41
     }
    },
    {
     "goc": "t1.l3",
     "do": [
      [
       "pose",
       "minh",
       "gasp",
       [
        -12.64,
        0.86
       ],
       true
      ],
      [
       "walk",
       "com",
       [
        -12.56,
        0.21
       ],
       [
        -11,
        1.8
       ],
       1.38,
       "pointAt"
      ]
     ],
     "focus": {
      "target": [
       -11.3032,
       0.72,
       -0.18
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t1.l4",
     "do": [
      [
       "pose",
       "tanaka",
       "holdShow",
       [
        -12.64,
        0.86
       ],
       true
      ]
     ]
    },
    {
     "goc": "t1.l5",
     "do": [
      [
       "pose",
       "com",
       "gasp",
       [
        -11.01,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -12.6298,
       0.72,
       -0.010000000000000009
      ],
      "dist": 3.17,
      "yaw": -9,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t1.l6",
     "do": [
      [
       "pose",
       "tanaka",
       "wave",
       [
        -12.64,
        0.86
       ],
       true
      ],
      [
       "show",
       "ship1"
      ],
      [
       "put",
       "ship1",
       [
        -8.25,
        1.06,
        -0.77
       ],
       null,
       2380,
       0.39
      ],
      [
       "fly",
       "sao",
       [
        -9.86,
        1.31,
        -0.46
       ],
       [
        -9,
        1
       ],
       2
      ]
     ],
     "focus": null
    }
   ],
   "leave": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "rideCom2"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "sluice0"
    ],
    [
     "hide",
     "sluice1"
    ],
    [
     "hide",
     "rideCom3"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "rideCom4"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ]
   ]
  },
  {
   "zone": "b",
   "title": "Hai hạt đậu sau lưng",
   "light": "day",
   "travelMs": 5300,
   "camera": {
    "target": [
     -1.83,
     1.04,
     -0.53
    ],
    "dist": 6.08,
    "yaw": 6,
    "pitch": 6,
    "fov": 41
   },
   "close": {
    "target": [
     -1.83,
     1.04,
     -0.53
    ],
    "dist": 5.12,
    "yaw": 6,
    "pitch": 6,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -2.97,
     "z": -0.12,
     "yaw": 48,
     "y": 0
    },
    "lichnho": {
     "x": -3.83,
     "z": -0.72,
     "yaw": 56,
     "y": 0
    },
    "sao": {
     "x": -1.71,
     "z": -0.76,
     "yaw": -24,
     "y": 1.22
    },
    "tanaka": {
     "x": -0.19000000000000017,
     "z": 0.02,
     "yaw": -55,
     "y": 0
    }
   },
   "setup": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "rideCom2"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "sluice0"
    ],
    [
     "hide",
     "sluice1"
    ],
    [
     "hide",
     "rideCom3"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "rideCom4"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ],
    [
     "show",
     "ship2"
    ],
    [
     "show",
     "rideCom2"
    ],
    [
     "board",
     "com",
     "rideCom2"
    ],
    [
     "show",
     "event2"
    ],
    [
     "show",
     "sluice0"
    ],
    [
     "show",
     "sluice1"
    ]
   ],
   "cham": [
    {
     "goc": "t2.c1",
     "at": "lichnho",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t2.c2",
     "at": "tanaka",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t2.c3",
     "at": "sao",
     "d": [
      0,
      0.24,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t2.l1",
     "do": [
      [
       "put",
       "ship2",
       [
        -3.6100000000000003,
        1.57,
        -1.54
       ],
       null,
       1450,
       0.34
      ]
     ]
    },
    {
     "goc": "t2.l2",
     "do": [
      [
       "walk",
       "com",
       [
        -2.68,
        0.04
       ],
       [
        -0.92,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "fly",
       "sao",
       [
        -1.2400000000000002,
        1.31,
        -0.76
       ],
       [
        -1.1500000000000001,
        2
       ],
       1.12
      ]
     ],
     "focus": {
      "target": [
       -1.7200000000000002,
       0.85,
       -0.53
      ],
      "dist": 4.52,
      "yaw": -14,
      "pitch": 11,
      "fov": 41
     }
    },
    {
     "goc": "t2.l3",
     "do": [
      [
       "pose",
       "sao",
       "gasp",
       [
        -2.49,
        0.86
       ],
       true
      ],
      [
       "put",
       "ship2",
       [
        0.94,
        1.63,
        -1.44
       ],
       null,
       1940,
       0.19
      ],
      [
       "fly",
       "sao",
       [
        -0.93,
        1.09,
        -0.67
       ],
       [
        -1.85,
        2
       ],
       1.34
      ]
     ],
     "focus": {
      "target": [
       -1.7562,
       1,
       -0.86
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t2.l4",
     "do": [
      [
       "pose",
       "lichnho",
       "wave",
       [
        -2.49,
        0.86
       ],
       true
      ],
      [
       "walk",
       "lichnho",
       [
        -3.14,
        -0.41
       ],
       [
        -0.9900000000000001,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "face",
       "com",
       [
        -1.23,
        -0.64
       ]
      ]
     ],
     "interactive": {
      "type": "tap",
      "hint": "Mở hai cửa lọc để đón giọt nước!",
      "doneText": "Cả hai bên cùng làm việc!",
      "targets": [
       {
        "at": "sluice0",
        "size": 80,
        "each": [
         [
          "glow",
          "sluice0",
          0.37,
          550,
          0
         ],
         [
          "put",
          "event2",
          [
           -2.1100000000000003,
           0.31,
           -0.76
          ],
          null,
          620,
          0.51
         ]
        ]
       },
       {
        "at": "sluice1",
        "size": 80,
        "each": [
         [
          "glow",
          "sluice1",
          0.37,
          550,
          0
         ],
         [
          "put",
          "event2",
          [
           -0.5700000000000001,
           0.31,
           -0.76
          ],
          null,
          620,
          0.51
         ]
        ]
       }
      ],
      "seq": true,
      "onDone": [
       [
        "pose",
        "com",
        "cheer",
        [
         -1.85,
         2
        ],
        true
       ]
      ]
     }
    },
    {
     "goc": "t2.l5",
     "do": [
      [
       "pose",
       "tanaka",
       "gasp",
       [
        -2.49,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -0.7378,
       0.72,
       -0.08
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t2.l6",
     "do": [
      [
       "pose",
       "lichnho",
       "holdShow",
       [
        -2.49,
        0.86
       ],
       true
      ]
     ],
     "focus": null
    }
   ],
   "leave": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "rideCom2"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "sluice0"
    ],
    [
     "hide",
     "sluice1"
    ],
    [
     "hide",
     "rideCom3"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "rideCom4"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ]
   ]
  },
  {
   "zone": "b",
   "title": "Hồ chứa và hạt muối",
   "light": "day",
   "travelMs": 2320,
   "camera": {
    "target": [
     1.87,
     1.04,
     -0.53
    ],
    "dist": 5.84,
    "yaw": -9,
    "pitch": 7,
    "fov": 41
   },
   "close": {
    "target": [
     1.87,
     1.04,
     -0.53
    ],
    "dist": 5.12,
    "yaw": -9,
    "pitch": 7,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": 1.1400000000000001,
     "z": 0.25,
     "yaw": 48,
     "y": 0
    },
    "lichnho": {
     "x": 0.14000000000000012,
     "z": -0.49,
     "yaw": 56,
     "y": 0
    },
    "sao": {
     "x": 1.3800000000000001,
     "z": -0.76,
     "yaw": -24,
     "y": 1.22
    },
    "tanaka": {
     "x": 3.51,
     "z": 0.02,
     "yaw": -55,
     "y": 0
    }
   },
   "setup": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "rideCom2"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "sluice0"
    ],
    [
     "hide",
     "sluice1"
    ],
    [
     "hide",
     "rideCom3"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "rideCom4"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ],
    [
     "show",
     "rideCom3"
    ],
    [
     "board",
     "com",
     "rideCom3"
    ],
    [
     "show",
     "event3"
    ]
   ],
   "cham": [
    {
     "goc": "t3.c1",
     "at": "sao",
     "d": [
      0,
      0.24,
      0
     ]
    },
    {
     "goc": "t3.c2",
     "at": "lichnho",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t3.c3",
     "at": "tanaka",
     "d": [
      0,
      0.55,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t3.l1",
     "do": [
      [
       "put",
       "event3",
       [
        3.34,
        0.55,
        -1.12
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "event3",
       [
        2.41,
        0.38,
        -0.72
       ],
       null,
       1380,
       0.47
      ]
     ]
    },
    {
     "goc": "t3.l2",
     "do": [
      [
       "pose",
       "lichnho",
       "holdShow",
       [
        1.21,
        0.86
       ],
       true
      ],
      [
       "walk",
       "com",
       [
        1.4200000000000002,
        0.41
       ],
       [
        2.7800000000000002,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "fly",
       "sao",
       [
        1.7200000000000002,
        1.31,
        -0.76
       ],
       [
        2.55,
        2
       ],
       1.12
      ],
      [
       "walk",
       "tanaka",
       [
        3.22,
        0.21
       ],
       [
        1.52,
        1.8
       ],
       1.38,
       "pointAt"
      ]
     ],
     "focus": {
      "target": [
       2.39,
       0.61,
       -0.53
      ],
      "dist": 2.98,
      "yaw": 17,
      "pitch": 10,
      "fov": 41
     }
    },
    {
     "goc": "t3.l3",
     "do": [
      [
       "pose",
       "lichnho",
       "pointAt",
       [
        1.21,
        0.86
       ],
       true
      ],
      [
       "fly",
       "sao",
       [
        2.77,
        1.09,
        -0.67
       ],
       [
        1.85,
        2
       ],
       1.34
      ]
     ],
     "focus": {
      "target": [
       0.7043000000000001,
       0.72,
       -0.59
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t3.l4",
     "do": [
      [
       "pose",
       "sao",
       "wave",
       [
        1.21,
        0.86
       ],
       true
      ],
      [
       "walk",
       "lichnho",
       [
        0.56,
        -0.41
       ],
       [
        2.71,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "face",
       "com",
       [
        2.47,
        -0.64
       ]
      ],
      [
       "put",
       "event3",
       [
        2.87,
        0.66,
        -0.87
       ],
       null,
       1160,
       0.32
      ]
     ]
    },
    {
     "goc": "t3.l5",
     "do": [
      [
       "pose",
       "tanaka",
       "wave",
       [
        1.21,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       2.9622,
       0.72,
       -0.08
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t3.l6",
     "do": [
      [
       "pose",
       "lichnho",
       "holdShow",
       [
        1.21,
        0.86
       ],
       true
      ]
     ],
     "focus": null
    }
   ],
   "leave": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "rideCom2"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "sluice0"
    ],
    [
     "hide",
     "sluice1"
    ],
    [
     "hide",
     "rideCom3"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "rideCom4"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ]
   ]
  },
  {
   "zone": "c",
   "title": "Uống nước lọc mát",
   "light": "day",
   "travelMs": 5300,
   "camera": {
    "target": [
     12.02,
     1.04,
     -0.53
    ],
    "dist": 6.16,
    "yaw": 7,
    "pitch": 6,
    "fov": 41
   },
   "close": {
    "target": [
     12.02,
     1.04,
     -0.53
    ],
    "dist": 5.12,
    "yaw": 7,
    "pitch": 6,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": 10.620000000000001,
     "z": -0.28,
     "yaw": 48,
     "y": 0
    },
    "lichnho": {
     "x": 9.77,
     "z": 0.14,
     "yaw": 56,
     "y": 0
    },
    "sao": {
     "x": 13.14,
     "z": -0.76,
     "yaw": -24,
     "y": 1.22
    },
    "tanaka": {
     "x": 13.66,
     "z": 0.02,
     "yaw": -55,
     "y": 0
    }
   },
   "setup": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "rideCom2"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "sluice0"
    ],
    [
     "hide",
     "sluice1"
    ],
    [
     "hide",
     "rideCom3"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "rideCom4"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ],
    [
     "show",
     "rideCom4"
    ],
    [
     "board",
     "com",
     "rideCom4"
    ],
    [
     "show",
     "event4"
    ]
   ],
   "cham": [
    {
     "goc": "t4.c1",
     "at": "com",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t4.c2",
     "at": "sao",
     "d": [
      0,
      0.24,
      0
     ]
    },
    {
     "goc": "t4.c3",
     "at": "lichnho",
     "d": [
      0,
      0.55,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t4.l1",
     "do": [
      [
       "pose",
       "com",
       "wave",
       [
        12.99,
        0.86
       ],
       true
      ],
      [
       "put",
       "event4",
       [
        13.49,
        0.55,
        -1.12
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "event4",
       [
        12.56,
        0.38,
        -0.72
       ],
       null,
       1380,
       0.47
      ]
     ]
    },
    {
     "goc": "t4.l2",
     "do": [
      [
       "walk",
       "com",
       [
        11.39,
        0.04
       ],
       [
        12.93,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "fly",
       "sao",
       [
        12.61,
        1.31,
        -0.76
       ],
       [
        12.7,
        2
       ],
       1.12
      ]
     ],
     "focus": {
      "target": [
       12.65,
       0.82,
       -0.53
      ],
      "dist": 4.13,
      "yaw": -19,
      "pitch": 19,
      "fov": 41
     }
    },
    {
     "goc": "t4.l3",
     "do": [
      [
       "fly",
       "sao",
       [
        12.92,
        1.09,
        -0.67
       ],
       [
        12,
        2
       ],
       1.34
      ]
     ],
     "interactive": {
      "type": "pick",
      "hint": "Ăn mì xong thấy khát, chọn gì?",
      "options": [
       "Nước lọc",
       "Thêm nước dùng mặn"
      ],
      "answer": 0,
      "doneText": "Nước lọc!",
      "onDone": [
       [
        "pose",
        "com",
        "cheer",
        [
         12,
         2
        ],
        true
       ]
      ]
     }
    },
    {
     "goc": "t4.l4",
     "do": [
      [
       "walk",
       "lichnho",
       [
        10.71,
        -0.41
       ],
       [
        12.86,
        1.8
       ],
       1.38,
       "pointAt"
      ],
      [
       "face",
       "com",
       [
        12.62,
        -0.64
       ]
      ],
      [
       "put",
       "event4",
       [
        13.02,
        0.66,
        -0.87
       ],
       null,
       1160,
       0.32
      ]
     ]
    },
    {
     "goc": "t4.l5",
     "do": [
      [
       "pose",
       "lichnho",
       "pointAt",
       [
        11.36,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       10.5059,
       0.72,
       0.04000000000000001
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t4.l6",
     "do": [
      [
       "pose",
       "tanaka",
       "wave",
       [
        11.36,
        0.86
       ],
       true
      ],
      [
       "walk",
       "com",
       [
        12.34,
        0.43
       ],
       [
        13.83,
        1.8
       ],
       1.38,
       "pointAt"
      ]
     ],
     "focus": null
    }
   ],
   "leave": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "rideCom2"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "sluice0"
    ],
    [
     "hide",
     "sluice1"
    ],
    [
     "hide",
     "rideCom3"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "rideCom4"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ]
   ]
  },
  {
   "zone": "a",
   "title": "Mì ngon, nước lọc mát",
   "light": "golden",
   "travelMs": 6000,
   "camera": {
    "target": [
     -11.99,
     1.07,
     -0.53
    ],
    "dist": 6.07,
    "yaw": -5,
    "pitch": 6,
    "fov": 41
   },
   "close": {
    "target": [
     -11.99,
     1.07,
     -0.53
    ],
    "dist": 5.12,
    "yaw": -5,
    "pitch": 6,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -12.94,
     "z": 0.09,
     "yaw": 44,
     "y": 0
    },
    "lichnho": {
     "x": -13.82,
     "z": -0.52,
     "yaw": 49,
     "y": 0
    },
    "sao": {
     "x": -12.46,
     "z": -0.58,
     "yaw": 19,
     "y": 1.35
    },
    "minh": {
     "x": -10.96,
     "z": -0.08,
     "yaw": -45,
     "y": 0
    },
    "tanaka": {
     "x": -10.09,
     "z": -0.78,
     "yaw": -45,
     "y": 0
    }
   },
   "setup": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "rideCom2"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "sluice0"
    ],
    [
     "hide",
     "sluice1"
    ],
    [
     "hide",
     "rideCom3"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "rideCom4"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ],
    [
     "show",
     "event5"
    ],
    [
     "hold",
     "com",
     "event5",
     {
      "offset": [
       0,
       0.025,
       0.263
      ]
     }
    ]
   ],
   "cham": [
    {
     "goc": "t5.c1",
     "at": "tanaka",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t5.c2",
     "at": "minh",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t5.c3",
     "at": "sao",
     "d": [
      0,
      0.24,
      0
     ]
    }
   ],
   "beats": [
    {
     "goc": "t5.l1",
     "do": [
      [
       "show",
       "ship5"
      ],
      [
       "put",
       "ship5",
       [
        -13.52,
        0.31,
        -1.07
       ],
       null,
       1770,
       0.17
      ]
     ]
    },
    {
     "goc": "t5.l2",
     "do": [
      [
       "pose",
       "minh",
       "wave",
       [
        -12.64,
        0.86
       ],
       true
      ],
      [
       "face",
       "com",
       [
        -11,
        0
       ]
      ]
     ],
     "focus": {
      "target": [
       -11.92,
       0.71,
       -0.53
      ],
      "dist": 3.45,
      "yaw": 10,
      "pitch": 10,
      "fov": 41
     }
    },
    {
     "goc": "t5.l3",
     "do": [
      [
       "pose",
       "tanaka",
       "wave",
       [
        -12.64,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -10.7203,
       0.72,
       -0.88
      ],
      "dist": 3.17,
      "yaw": 7,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t5.l4",
     "do": [
      [
       "pose",
       "com",
       "wave",
       [
        -11.01,
        0.86
       ],
       true
      ],
      [
       "glow",
       "event5",
       0.37,
       550,
       0
      ],
      [
       "emit",
       "sparkle",
       [
        -11.96,
        0.65,
        -0.63
       ],
       {
        "n": 16,
        "area": [
         0.37,
         0.29,
         0.13
        ]
       }
      ]
     ]
    },
    {
     "goc": "t5.l5",
     "do": [
      [
       "emit",
       "star",
       [
        -11.9,
        1.14,
        -0.63
       ],
       {
        "n": 22,
        "area": [
         1.3,
         0.36,
         0.2
        ]
       }
      ]
     ]
    },
    {
     "text": "Đến lượt bé phá án!",
     "do": [],
     "interactive": {
      "type": "quiz"
     }
    },
    {
     "goc": "ket",
     "do": [
      [
       "pose",
       "com",
       "cheer",
       [
        -12,
        2
       ],
       true
      ],
      [
       "pose",
       "lichnho",
       "wave",
       [
        -12,
        2
       ],
       true
      ],
      [
       "emit",
       "confetti",
       [
        -11.88,
        1.66,
        -0.63
       ],
       {
        "n": 27
       }
      ]
     ]
    }
   ],
   "leave": [
    [
     "hide",
     "event1"
    ],
    [
     "hide",
     "ship1"
    ],
    [
     "hide",
     "ship2"
    ],
    [
     "hide",
     "rideCom2"
    ],
    [
     "hide",
     "event2"
    ],
    [
     "hide",
     "sluice0"
    ],
    [
     "hide",
     "sluice1"
    ],
    [
     "hide",
     "rideCom3"
    ],
    [
     "hide",
     "event3"
    ],
    [
     "hide",
     "rideCom4"
    ],
    [
     "hide",
     "event4"
    ],
    [
     "hide",
     "event5"
    ],
    [
     "hide",
     "ship5"
    ]
   ]
  }
 ],
 "sharedProps": [
  "mi",
  "tau",
  "raft",
  "nuoc",
  "archway",
  "giot",
  "sohon"
 ]
}
