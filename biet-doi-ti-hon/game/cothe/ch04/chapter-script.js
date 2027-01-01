// Đường Trượt Thực Quản
export const CHAPTER_SCRIPT = {
 "n": 4,
 "id": "cothe-ch04",
 "v": 4,
 "icon": "🥖",
 "cast": [
  "lichnho",
  "may",
  "minh"
 ],
 "props": {
  "nap": {
   "model": "napLa",
   "zone": "b",
   "at": [
    -1.3199999999999998,
    0.93,
    -1.98
   ],
   "scale": 1,
   "rot": [
    0,
    0,
    103
   ],
   "hidden": false
  },
  "event1": {
   "model": "banh",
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
    -2.64,
    1.48,
    -1.25
   ],
   "scale": 0.85,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "event2": {
   "model": "banh",
   "zone": "b",
   "at": [
    0.29,
    0.976,
    -0.83
   ],
   "scale": 0.8,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "event3": {
   "model": "banh",
   "zone": "b",
   "at": [
    0.29,
    0.976,
    -0.83
   ],
   "scale": 0.8,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "event4": {
   "model": "banh",
   "zone": "b",
   "at": [
    0.29,
    0.976,
    -0.83
   ],
   "scale": 0.8,
   "rot": [
    0,
    0,
    0
   ],
   "hidden": true
  },
  "event5": {
   "model": "sohon",
   "zone": "c",
   "at": [
    12.04,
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
   "zone": "c",
   "at": [
    14.27,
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
   "title": "Sặc bánh mì",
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
    "may": {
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
     "event2"
    ],
    [
     "hide",
     "event3"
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
     "at": "may",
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
       "may",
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
     "goc": "t1.l4",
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
       "may",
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
     "goc": "t1.l7",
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
     "event2"
    ],
    [
     "hide",
     "event3"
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
   "title": "Ngã ba cổ họng",
   "light": "day",
   "travelMs": 5300,
   "camera": {
    "target": [
     0,
     1.1,
     -0.86
    ],
    "dist": 6.18,
    "yaw": -4,
    "pitch": 8,
    "fov": 41
   },
   "close": {
    "target": [
     0,
     1.1,
     -0.86
    ],
    "dist": 5.12,
    "yaw": -4,
    "pitch": 8,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -1.9,
     "z": -0.14,
     "yaw": 46,
     "y": 0
    },
    "lichnho": {
     "x": -2.78,
     "z": -0.52,
     "yaw": 58,
     "y": 0
    },
    "sao": {
     "x": 2.16,
     "z": -0.92,
     "yaw": -42,
     "y": 1.54
    },
    "may": {
     "x": 2.14,
     "z": -0.12,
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
     "event2"
    ],
    [
     "hide",
     "event3"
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
     "turn",
     "nap",
     [
      0,
      0,
      0
     ],
     0
    ],
    [
     "show",
     "event2"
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
     "at": "may",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t2.c3",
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
     "goc": "t2.l1",
     "do": []
    },
    {
     "goc": "t2.l2",
     "do": [
      [
       "pose",
       "lichnho",
       "holdShow",
       [
        -0.64,
        0.86
       ],
       true
      ],
      [
       "face",
       "com",
       [
        0.22,
        -1.6
       ]
      ],
      [
       "fly",
       "sao",
       [
        2.36,
        1.82,
        -0.92
       ],
       [
        0,
        1
       ],
       1.02
      ],
      [
       "put",
       "ship2",
       [
        -3.43,
        1.91,
        -2.28
       ],
       null,
       1300,
       0.19
      ]
     ],
     "focus": {
      "target": [
       0.02,
       1.14,
       -1.63
      ],
      "dist": 4.52,
      "yaw": 6,
      "pitch": 9,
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
        -0.64,
        0.86
       ],
       true
      ],
      [
       "face",
       "may",
       [
        0.4,
        -1.21
       ]
      ]
     ],
     "focus": {
      "target": [
       0.12,
       1.12,
       -1.33
      ],
      "dist": 5.12,
      "yaw": -7,
      "pitch": 9,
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
        -0.64,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -0.22,
       1.26,
       -1.54
      ],
      "dist": 4.94,
      "yaw": -2,
      "pitch": 7,
      "fov": 41
     },
     "interactive": {
      "type": "tap",
      "hint": "Chạm chiếc lá để khép ống thở!",
      "doneText": "Nắp đã khép, lối vào thực quản vẫn mở!",
      "targets": [
       {
        "at": [
         -1.504459864561969,
         1.728983453123893,
         -1.905
        ],
        "size": 106,
        "do": [
         [
          "turn",
          "nap",
          [
           0,
           0,
           -103
          ],
          640,
          [
           0,
           0,
           0
          ]
         ]
        ]
       }
      ],
      "seq": false,
      "onDone": [
       [
        "turn",
        "nap",
        [
         0,
         0,
         -103
        ],
        0,
        [
         0,
         0,
         0
        ]
       ],
       [
        "pose",
        "com",
        "cheer",
        [
         0,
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
       "lichnho",
       "pointAt",
       [
        -0.64,
        0.86
       ],
       true
      ],
      [
       "put",
       "event2",
       [
        1.42,
        0.6900000000000001,
        -2.93
       ],
       null,
       860,
       0.035
      ],
      [
       "delay",
       860,
       [
        "put",
        "event2",
        [
         1.42,
         0.6000000000000001,
         -4.34
        ],
        null,
        470,
        0
       ]
      ],
      [
       "delay",
       1340,
       [
        "hide",
        "event2"
       ]
      ]
     ],
     "focus": {
      "target": [
       0.14,
       1.08,
       -1.55
      ],
      "dist": 4.38,
      "yaw": -5,
      "pitch": 10,
      "fov": 41
     }
    },
    {
     "goc": "t2.l6",
     "do": [
      [
       "pose",
       "may",
       "holdShow",
       [
        -0.64,
        0.86
       ],
       true
      ],
      [
       "hide",
       "event2"
      ],
      [
       "turn",
       "nap",
       [
        0,
        0,
        0
       ],
       690,
       [
        0,
        0,
        -103
       ]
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
     "event2"
    ],
    [
     "hide",
     "event3"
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
   "title": "Vì sao bị sặc",
   "light": "day",
   "travelMs": 2060,
   "camera": {
    "target": [
     -0.16,
     1.1,
     -0.86
    ],
    "dist": 5.85,
    "yaw": 9,
    "pitch": 8,
    "fov": 41
   },
   "close": {
    "target": [
     -0.16,
     1.1,
     -0.86
    ],
    "dist": 5.12,
    "yaw": 9,
    "pitch": 8,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -1.52,
     "z": 0.13,
     "yaw": 46,
     "y": 0
    },
    "lichnho": {
     "x": -2.43,
     "z": -0.52,
     "yaw": 58,
     "y": 0
    },
    "sao": {
     "x": 2.16,
     "z": -0.92,
     "yaw": -42,
     "y": 1.54
    },
    "may": {
     "x": 2.14,
     "z": -0.12,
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
     "event2"
    ],
    [
     "hide",
     "event3"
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
     "turn",
     "nap",
     [
      0,
      0,
      0
     ],
     0
    ],
    [
     "show",
     "event3"
    ]
   ],
   "cham": [
    {
     "goc": "t3.c1",
     "at": "com",
     "d": [
      0,
      0.55,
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
     "goc": "t3.l1",
     "do": [
      [
       "pose",
       "com",
       "gasp",
       [
        0.99,
        0.86
       ],
       true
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
        -0.64,
        0.86
       ],
       true
      ],
      [
       "face",
       "com",
       [
        0.22,
        -1.6
       ]
      ],
      [
       "fly",
       "sao",
       [
        2.36,
        1.82,
        -0.92
       ],
       [
        0,
        1
       ],
       1.02
      ],
      [
       "put",
       "event3",
       [
        -0.5,
        0.74,
        -1.9300000000000002
       ],
       null,
       780,
       0.03
      ]
     ],
     "focus": {
      "target": [
       -0.37,
       1.14,
       -1.34
      ],
      "dist": 4.24,
      "yaw": 8,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t3.l3",
     "do": [
      [
       "pose",
       "lichnho",
       "wave",
       [
        -0.64,
        0.86
       ],
       true
      ],
      [
       "face",
       "may",
       [
        0.4,
        -1.21
       ]
      ],
      [
       "put",
       "event3",
       [
        -2.49,
        1.93,
        -0.37
       ],
       null,
       830,
       0.43
      ],
      [
       "emit",
       "sparkle",
       [
        -0.5,
        0.93,
        -2.12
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
     ],
     "focus": {
      "target": [
       -0.85,
       1.25,
       -1.13
      ],
      "dist": 5.12,
      "yaw": -2,
      "pitch": 9,
      "fov": 41
     }
    },
    {
     "goc": "t3.l4",
     "do": [
      [
       "pose",
       "may",
       "wave",
       [
        -0.64,
        0.86
       ],
       true
      ],
      [
       "hide",
       "event3"
      ]
     ]
    },
    {
     "goc": "t3.l5",
     "do": [
      [
       "pose",
       "lichnho",
       "wave",
       [
        -0.64,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -1.6281,
       0.72,
       -0.62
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
       "sao",
       "wave",
       [
        -0.64,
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
     "event2"
    ],
    [
     "hide",
     "event3"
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
   "title": "Gác cửa nắp lá",
   "light": "day",
   "travelMs": 2250,
   "camera": {
    "target": [
     0.05,
     1.1,
     -0.86
    ],
    "dist": 6.1,
    "yaw": -8,
    "pitch": 8,
    "fov": 41
   },
   "close": {
    "target": [
     0.05,
     1.1,
     -0.86
    ],
    "dist": 5.12,
    "yaw": -8,
    "pitch": 8,
    "fov": 41
   },
   "auto": false,
   "startActors": {
    "com": {
     "x": -1.81,
     "z": -0.08,
     "yaw": 46,
     "y": 0
    },
    "lichnho": {
     "x": -2.68,
     "z": -0.52,
     "yaw": 58,
     "y": 0
    },
    "sao": {
     "x": 2.16,
     "z": -0.92,
     "yaw": -42,
     "y": 1.54
    },
    "may": {
     "x": 2.14,
     "z": -0.12,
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
     "event2"
    ],
    [
     "hide",
     "event3"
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
     "turn",
     "nap",
     [
      0,
      0,
      0
     ],
     0
    ],
    [
     "show",
     "event4"
    ],
    [
     "hide",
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
     "at": "lichnho",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t4.c3",
     "at": "may",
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
        0.99,
        0.86
       ],
       true
      ]
     ]
    },
    {
     "goc": "t4.l2",
     "do": [
      [
       "face",
       "com",
       [
        0.22,
        -1.6
       ]
      ],
      [
       "fly",
       "sao",
       [
        2.36,
        1.82,
        -0.92
       ],
       [
        0,
        1
       ],
       1.02
      ]
     ],
     "focus": {
      "target": [
       -0.23,
       1.06,
       -1.22
      ],
      "dist": 5.07,
      "yaw": -9,
      "pitch": 9,
      "fov": 41
     }
    },
    {
     "goc": "t4.l3",
     "do": [
      [
       "face",
       "may",
       [
        0.4,
        -1.21
       ]
      ],
      [
       "put",
       "event4",
       [
        0.29,
        1.75,
        -0.83
       ],
       null,
       0,
       0
      ],
      [
       "put",
       "event4",
       [
        0.29,
        0.976,
        -0.83
       ],
       null,
       930,
       0.05
      ]
     ],
     "interactive": {
      "type": "pick",
      "hint": "Miếng ăn đi về dạ dày qua đâu?",
      "options": [
       "Thực quản",
       "Khí quản"
      ],
      "answer": 0,
      "doneText": "Thực quản!",
      "onDone": [
       [
        "pose",
        "com",
        "cheer",
        [
         0,
         2
        ],
        true
       ]
      ]
     },
     "focus": {
      "target": [
       0.03,
       1.08,
       -1.56
      ],
      "dist": 5.12,
      "yaw": 4,
      "pitch": 10,
      "fov": 41
     }
    },
    {
     "goc": "t4.l4",
     "do": [
      [
       "pose",
       "sao",
       "gasp",
       [
        -0.64,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       -0.09,
       1.2,
       -1.62
      ],
      "dist": 4.6,
      "yaw": 2,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t4.l5",
     "do": [
      [
       "turn",
       "nap",
       [
        0,
        0,
        -103
       ],
       660,
       [
        0,
        0,
        0
       ]
      ],
      [
       "delay",
       660,
       [
        "put",
        "event4",
        [
         1.42,
         0.6900000000000001,
         -2.93
        ],
        null,
        860,
        0.035
       ]
      ],
      [
       "delay",
       660,
       [
        "delay",
        860,
        [
         "put",
         "event4",
         [
          1.42,
          0.6000000000000001,
          -4.34
         ],
         null,
         470,
         0
        ]
       ]
      ],
      [
       "delay",
       660,
       [
        "delay",
        1340,
        [
         "hide",
         "event4"
        ]
       ]
      ]
     ],
     "focus": {
      "target": [
       0.11,
       1.15,
       -1.54
      ],
      "dist": 4.46,
      "yaw": 0,
      "pitch": 8,
      "fov": 41
     }
    },
    {
     "goc": "t4.l6",
     "do": [
      [
       "pose",
       "may",
       "wave",
       [
        -0.64,
        0.86
       ],
       true
      ],
      [
       "hide",
       "event4"
      ],
      [
       "turn",
       "nap",
       [
        0,
        0,
        0
       ],
       690,
       [
        0,
        0,
        -103
       ]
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
     "event2"
    ],
    [
     "hide",
     "event3"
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
   "title": "Đường trượt mềm",
   "light": "golden",
   "travelMs": 5300,
   "camera": {
    "target": [
     12.01,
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
     12.01,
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
     "x": 11.06,
     "z": 0.09,
     "yaw": 44,
     "y": 0
    },
    "lichnho": {
     "x": 10.18,
     "z": -0.52,
     "yaw": 49,
     "y": 0
    },
    "sao": {
     "x": 11.54,
     "z": -0.58,
     "yaw": 19,
     "y": 1.35
    },
    "minh": {
     "x": 13.04,
     "z": -0.08,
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
     "event2"
    ],
    [
     "hide",
     "event3"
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
     "at": "lichnho",
     "d": [
      0,
      0.55,
      0
     ]
    },
    {
     "goc": "t5.c2",
     "at": "com",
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
        10.48,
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
       "lichnho",
       "holdShow",
       [
        11.36,
        0.86
       ],
       true
      ],
      [
       "face",
       "com",
       [
        13,
        0
       ]
      ]
     ],
     "focus": {
      "target": [
       12.08,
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
       "com",
       "wave",
       [
        12.99,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       11.3702,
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
     "goc": "t5.l4",
     "do": []
    },
    {
     "goc": "t5.l5",
     "do": [
      [
       "pose",
       "minh",
       "gasp",
       [
        11.36,
        0.86
       ],
       true
      ]
     ],
     "focus": {
      "target": [
       12.6968,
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
     "goc": "t5.l6",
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
        12.04,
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
     ],
     "focus": {
      "target": [
       11.3702,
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
     "goc": "t5.l7",
     "do": [
      [
       "emit",
       "star",
       [
        12.1,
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
        12,
        2
       ],
       true
      ],
      [
       "pose",
       "lichnho",
       "wave",
       [
        12,
        2
       ],
       true
      ],
      [
       "emit",
       "confetti",
       [
        12.12,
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
     "event2"
    ],
    [
     "hide",
     "event3"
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
  "napLa",
  "banh",
  "tau",
  "sohon"
 ]
}
